"""Audit reproductible des observations SNCF TGV mensuelles.
Ne modifie jamais la source ; aucun score prédictif et aucune imputation globale.
Python standard uniquement. Usage : python scripts/audit_sncf.py --csv fichier.csv
Sans --csv : téléchargement de la ressource officielle.
"""
import argparse, csv, hashlib, io, json, math, re, unicodedata, urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

URLS = [
    "https://www.data.gouv.fr/api/1/datasets/r/91fe399d-cafa-4e72-8ba3-56d8717fdad4",
    "https://ressources.data.sncf.com/api/explore/v2.1/catalog/datasets/regularite-mensuelle-tgv-aqst/exports/csv?lang=fr&use_labels=true&delimiter=%3B",
]
def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in s if not unicodedata.combining(c)).lower()).strip()
def numeric(s):
    return float(s.replace("\u202f", "").replace("\xa0", "").replace(" ", "").replace(",", "."))
def read_file(path):
    if path:
        return Path(path).read_bytes(), str(path)
    errors = []
    for url in URLS:
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"AI-Engineering-educational-audit/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read(20_000_001)
            if len(data) > 20_000_000 or len(data)<1000 or data.lstrip().startswith(b"<"):
                raise ValueError("Réponse non CSV ou taille inattendue")
            return data, url
        except Exception as e:
            errors.append(f"{url}: {e}")
    raise RuntimeError("Téléchargement impossible : " + " ; ".join(errors))

def audit(data, source, out):
    out.mkdir(parents=True, exist_ok=True)
    (out/"raw.csv").write_bytes(data)
    text = data.decode("utf-8-sig")
    dialect = csv.Sniffer().sniff(text[:20000], delimiters=";,\t")
    reader = csv.DictReader(io.StringIO(text), dialect=dialect)
    headers = reader.fieldnames or []
    if len(headers)<10 or len(headers)!=len(set(headers)):
        raise ValueError(f"Schéma inattendu : {headers}")
    rows = list(reader)
    if not rows or any(None in r or any(v is None for v in r.values()) for r in rows):
        raise ValueError("CSV vide ou lignes mal formées ; aucune correction automatique")
    names = {h:norm(h) for h in headers}
    def find(*preds):
        matches=[h for h,n in names.items() if all(p(n) for p in preds)]
        if len(matches)!=1:
            raise ValueError(f"Colonne ambiguë ou absente : {matches}; schéma : {headers}")
        return matches[0]
    date = find(lambda n:n in {"date","mois","periode"})
    depart = find(lambda n:"gare" in n,lambda n:"depart" in n)
    arrivee = find(lambda n:"gare" in n,lambda n:"arrivee" in n)
    service = next((h for h,n in names.items() if n=="service"),None)
    keys = [date,depart,arrivee]+([service] if service else [])
    kinds={}
    for h,n in names.items():
        if h in keys or "commentaire" in n: continue
        if n.startswith(("prct ","pourcentage ","pct ")) or "pourcentage" in n: kinds[h]="percent"
        elif n.startswith(("nombre ","nb ")): kinds[h]="count"
        elif "duree" in n or "retard moyen" in n or "retard moyenne" in n: kinds[h]="mean"
    if len(kinds)<5:
        raise ValueError("Reconnaissance insuffisante des colonnes numériques : "+str(names))
    missing_before={h:sum(not r[h].strip() for r in rows) for h in headers}
    events=Counter()
    changes=[]
    quarantine=[]
    clean=[]
    seen=set()
    def change(rownum,row,h,new,reason):
        old=row[h]
        if old!=new:
            changes.append({"ligne_csv":rownum,"colonne":h,"avant":old,"apres":new,"raison":reason})
            events[reason]+=1
            row[h]=new
    for i, original in enumerate(rows,2):
        fingerprint=tuple(original[h] for h in headers)
        if fingerprint in seen:
            events["doublon_exact_supprime"]+=1
            changes.append({"ligne_csv":i,"colonne":"*","avant":"ligne identique","apres":"exclue","raison":"doublon_exact_supprime"})
            continue
        seen.add(fingerprint)
        row=original.copy()
        for h in headers:
            change(i,row,h,row[h].strip(),"espaces_externes")
        for h in [depart,arrivee]:
            change(i,row,h," ".join(row[h].split()).upper(),"normalisation_gare")
        try:
            value=row[date]
            dt=None
            for fmt in ("%Y-%m","%Y-%m-%d","%d/%m/%Y","%m/%Y"):
                try: dt=datetime.strptime(value,fmt);break
                except ValueError: pass
            if dt is None or any(not row[h] for h in keys):
                raise ValueError("clé incomplète ou date invalide")
            change(i,row,date,dt.strftime("%Y-%m"),"date_mensuelle")
        except ValueError:
            quarantine.append((i,"cle_invalide",row));events["cle_invalide"]+=1;continue
        for h,kind in kinds.items():
            value=row[h]
            if not value:continue
            try:
                x=numeric(value)
                if not math.isfinite(x): raise ValueError()
                if kind=="count" and (x<0 or not x.is_integer()):raise ValueError()
                if kind=="percent" and not 0<=x<=100:raise ValueError()
                if "duree" in names[h] and x<0:raise ValueError()
            except ValueError:
                change(i,row,h,"","valeur_numerique_invalide_vers_manquant")
                continue
            # Retards moyens négatifs possibles (avance) : ne pas les supprimer.
            if kind=="mean" and x<0:events["moyenne_negative_a_examiner"]+=1
            change(i,row,h,str(int(x)) if kind=="count" else format(x,".15g"),"format_numerique")
        clean.append((i,row))
    groups=defaultdict(list)
    for i,row in clean:groups[tuple(row[h] for h in keys)].append((i,row))
    retained=[]
    for group in groups.values():
        distinct={tuple(row[h] for h in headers) for _,row in group}
        if len(distinct)>1:
            for i,row in group:quarantine.append((i,"conflit_cle",row));events["conflit_cle"]+=1
        else:
            retained.append(group[0][1])
            for i,_ in group[1:]:
                events["doublon_apres_normalisation"]+=1
                changes.append({"ligne_csv":i,"colonne":"*","avant":"ligne équivalente","apres":"exclue","raison":"doublon_apres_normalisation"})
    retained.sort(key=lambda r:tuple(r[h] for h in keys))
    def write(name, columns, records):
        with (out/name).open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=columns);w.writeheader();w.writerows(records)
    write("clean.csv",headers,retained)
    write("quarantine.csv",["ligne_csv","raison"]+headers,[{"ligne_csv":i,"raison":why,**r} for i,why,r in quarantine])
    write("changes.csv",["ligne_csv","colonne","avant","apres","raison"],changes)
    missing_after={h:sum(not r[h] for r in retained) for h in headers}
    report={"source":source,"sha256":hashlib.sha256(data).hexdigest(),
            "rows_raw":len(rows),"columns":len(headers),"headers":headers,
            "key":keys,"numeric_fields":kinds,"rows_clean":len(retained),
            "rows_quarantine":len(quarantine),"events":dict(events),
            "missing_raw":{h:n for h,n in missing_before.items() if n},
            "missing_clean":{h:n for h,n in missing_after.items() if n},
            "first_month":retained[0][date] if retained else None,
            "last_month":retained[-1][date] if retained else None,
            "notes":["Les cellules absentes restent absentes : absence structurelle, mesure non renseignée ou valeur invalide à distinguer.",
                     "Pas d'imputation des cibles, commentaires ou statistiques du mois à prédire.",
                     "Les conflits de clé sont isolés ; les retards extrêmes restent conservés.",
                     "Les contrôles de cohérence entre compteurs et dénominateurs nécessitent la définition métier des champs."]}
    assert len(rows)==len(retained)+len(quarantine)+events["doublon_exact_supprime"]+events["doublon_apres_normalisation"]
    assert len({tuple(r[h] for h in keys) for r in retained})==len(retained)
    (out/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return report

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--csv");p.add_argument("--out",default="audit_sncf")
    a=p.parse_args()
    audit(*read_file(a.csv),Path(a.out))
