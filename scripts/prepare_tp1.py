"""Prépare le TP1 étudiant : données, notebook et ressources pédagogiques."""
from pathlib import Path
import hashlib, zipfile, json, re
root = Path(__file__).resolve().parents[1]
folder = root / 'docs/assets/downloads/jour-01/tp1'
source = root / 'scripts/tp1_student_source.zip'
assert hashlib.sha256(source.read_bytes()).hexdigest() == 'f82ced487488e47aa0a5790ca78daf9c0aadcca5eaa03dc00ccc76e9d3de88f8', 'Archive source non conforme'
mapping = {'TP1_Rail_Intelligence.ipynb':'TP1_Rail_Intelligence.ipynb',
           'railway_raw.csv':'railway_raw.csv', 'autocorrection.py':'autocorrection.py',
           'controles.json':'controles.json','requirements.txt':'requirements.txt',
           'dictionnaire.md':'dictionnaire.txt','LISEZ_MOI.md':'LISEZ_MOI.txt'}
with zipfile.ZipFile(source) as z:
    assert len(z.namelist()) == len(mapping) and set(z.namelist()) == set(mapping)
    assert z.testzip() is None
    data = {n:z.read(n) for n in z.namelist()}
nb = json.loads(data['TP1_Rail_Intelligence.ipynb'])
intro = ''.join(nb['cells'][0]['source'])
intro = intro.replace(' · Durée cible : 1 h 15','')
def simplify_table(m):
    rows = m.group().strip().splitlines()[2:]
    return '| Étape | Travail essentiel |\n|---|---|\n' + '\n'.join(
        re.sub(r'^\| (.*?) \| [^|]+ \| (.*?) \|$',r'| \1 | \2 |',line)
        for line in rows if not line.startswith('| **Total**')) + '\n\n'
intro = re.sub(r'\| Étape \| Temps cible \| Travail essentiel \|.*?\n\n', simplify_table, intro, flags=re.S)
intro = intro.replace('Le temps est indicatif, hors installation préalable des bibliothèques. ','')
nb['cells'][0]['source'] = intro.splitlines(keepends=True)
end = ''.join(nb['cells'][69]['source'])
end = re.sub(r'\n\nBarème indicatif /20[^\n]*','',end)
nb['cells'][69]['source'] = end.splitlines(keepends=True)
data['TP1_Rail_Intelligence.ipynb'] = json.dumps(nb,ensure_ascii=False,indent=1).encode()
data['LISEZ_MOI.md'] = data['LISEZ_MOI.md'].replace(b' | 75 min',b'')
ac = data['autocorrection.py'].decode()
ac = ac.replace("    total=len(SPEC['frames'])+len(SPEC['objects'])\n    ok=sum(RESULTATS.values()); print(f'{ok}/{total} étapes validées — tests formatifs, pas une note officielle.')", "    print('Bilan des contrôles pédagogiques :')")
data['autocorrection.py'] = ac.encode()
archive = folder / 'TP1_Rail_Intelligence_Etudiant.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for name,content in data.items():
        z.writestr(name,content)
for name,dest in mapping.items():
    (folder/dest).write_bytes(data[name])
(root/'docs/jour-01/tp1/index.md').write_bytes((root/'scripts/tp1_v2_page.md').read_bytes())
print('TP1 : archive étudiante, ressources et page installées.')
