"""Executer les exemples locaux autorises du Jour 3 et preparer le TP4.
Aucun appel LLM ni serveur reseau. Les tests utilisent des modeles de fixture.
"""
from pathlib import Path
import ast, html, json, os, re, subprocess, sys, zipfile
from xml.etree import ElementTree as ET

root=Path(__file__).resolve().parents[1]
folder=root/"docs/assets/downloads/jour-03/tp4"
names=["TP4_Rail_Intelligence.ipynb","service.py","client_tool.py","test_service.py","requirements.txt","LISEZ_MOI.txt"]
nb=json.loads((folder/names[0]).read_text(encoding="utf-8"))
assert nb["nbformat"]==4
code=[c for c in nb["cells"] if c["cell_type"]=="code"]
assert sum("raise NotImplementedError" in "".join(c["source"]) for c in code)==4
for c in code:
    ast.parse("".join(c["source"]))
    assert not c["outputs"] and c["execution_count"] is None
for name in ["service.py","client_tool.py","test_service.py"]:
    ast.parse((folder/name).read_text(encoding="utf-8"))
env={**os.environ,"PYTHONHASHSEED":"0","MPLBACKEND":"Agg"}
for key in list(env):
    if key.endswith("_API_KEY") or key in ("GH_TOKEN","GITHUB_TOKEN"):
        env.pop(key,None)
subprocess.run([sys.executable,"-m","unittest","-v","test_service"],cwd=folder,
               env=env,check=True,timeout=120)
# Ne mettre dans l'archive que les ressources etudiantes explicites.
with zipfile.ZipFile(folder/"TP4_Rail_Intelligence_Etudiant.zip","w",zipfile.ZIP_DEFLATED) as z:
    for name in names:
        z.write(folder/name,name)

manifest={
    "07-agentic-ai/boucle.md":["etat"],
    "07-agentic-ai/react.md":["react"],
    "07-agentic-ai/plan-execute.md":["plan"],
    "08-multi-agents/orchestration.md":["supervisor"],
    "09-ai-assisted-dev/index.md":["review"],
    "10-mlops/serving.md":["fastapi"],
    "10-mlops/monitoring.md":["monitoring"]
}
fence=chr(96)*3
python_block=re.compile(r"^"+fence+r"python[ \t]*\n(.*?)^"+fence+r"[ \t]*$",re.M|re.S)
console=re.compile(r'\s*(<div class="j2-console" data-j3-example="([^"]+)">.*?</div>\s*<pre><code>)(.*?)(</code></pre>\s*</div>)',re.S)
seen=set()
for p in (root/"docs/jour-03").rglob("*.md"):
    text=p.read_text(encoding="utf-8")
    assert "Plan — à rédiger" not in text and "Chapitre à rédiger" not in text,p
    rel=p.relative_to(root/"docs/jour-03").as_posix()
    repl=[]
    for m in python_block.finditer(text):
        ast.parse(m.group(1))
        c=console.match(text,m.end())
        if c is None:
            continue
        prefix,key,_,suffix=c.groups()
        assert key in manifest.get(rel,[]) and key not in seen,key
        r=subprocess.run([sys.executable,"-c",m.group(1)],cwd=root,
                         env=env,capture_output=True,text=True,timeout=90,check=True)
        assert r.stdout.strip(),key
        prefix=prefix.replace("Sortie attendue · à vérifier à la compilation","Sortie exécutée · calcul local")
        repl.append((c.start(),c.end(),"\n\n"+prefix+html.escape(r.stdout.rstrip())+suffix))
        seen.add(key)
        print(f"Exemple local {key} :\n{r.stdout.rstrip()}")
    for start,end,value in reversed(repl):
        text=text[:start]+value+text[end:]
    p.write_text(text,encoding="utf-8")
assert seen=={key for ids in manifest.values() for key in ids},seen
for p in (root/"docs/assets/diagrams/jour-03").glob("*.svg"):
    ET.parse(p)
print(f"Jour 3 : {len(seen)} exemples executes, tests service, SVG et archive TP4 verifies.")
