"""Capturer les exemples locaux autorisés lors de la compilation.

Aucun modèle externe ni clé API. La sortie réelle remplace la console
attendue dans la copie de build. Les autres consoles restent illustratives.
"""
from pathlib import Path
import ast, html, os, re, subprocess, sys
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
manifest = {
  "docs/jour-02/04-generative-ai/tokens.md": [
    "tokens-mini"
  ],
  "docs/jour-02/04-generative-ai/embeddings.md": [
    "cosine"
  ],
  "docs/jour-02/04-generative-ai/transformers.md": [
    "attention"
  ],
  "docs/jour-02/04-generative-ai/generation.md": [
    "temperature"
  ],
  "docs/jour-02/05-llm-engineering/prompts.md": [
    "prompt"
  ],
  "docs/jour-02/05-llm-engineering/structured.md": [
    "pydantic"
  ],
  "docs/jour-02/05-llm-engineering/tools.md": [
    "dispatch"
  ],
  "docs/jour-02/06-rag/pipeline.md": [
    "split",
    "langchain-split"
  ],
  "docs/jour-02/06-rag/vecteurs.md": [
    "chroma"
  ],
  "docs/jour-02/06-rag/orchestration.md": [
    "orchestration"
  ],
  "docs/jour-02/06-rag/evaluation.md": [
    "metrics"
  ]
}
fence = chr(96)*3
python_block = re.compile(r'^'+fence+r'python[ \t]*\n(.*?)^'+fence+r'[ \t]*$', re.M | re.S)
console = re.compile(
    r'\s*(<div class="j2-console" data-example="([^"]+)">.*?</div>\s*<pre><code>)(.*?)(</code></pre>\s*</div>)',
    re.S)
seen = set()
env = {**os.environ, "PYTHONHASHSEED":"0", "ANONYMIZED_TELEMETRY":"False",
       "MPLBACKEND":"Agg", "HF_HUB_OFFLINE":"1", "TRANSFORMERS_OFFLINE":"1",
       "LANGCHAIN_TRACING_V2":"false", "LANGSMITH_TRACING":"false"}
for key in list(env):
    if key.endswith("_API_KEY") or key in ("GH_TOKEN", "GITHUB_TOKEN"):
        env.pop(key, None)
for rel, ids in manifest.items():
    p = root/rel
    text = p.read_text(encoding="utf-8")
    replacements = []
    for m in python_block.finditer(text):
        c = console.match(text, m.end())
        if c is None:
            continue
        prefix, key, _, suffix = c.groups()
        assert key in ids and key not in seen, key
        source = m.group(1)
        ast.parse(source)
        # Exemples locaux audités ; ce n'est pas une sandbox pour code non fiable.
        r = subprocess.run([sys.executable, "-c", source], cwd=root,
                           env=env, text=True, capture_output=True, timeout=90)
        if r.returncode:
            raise RuntimeError(f"{key}: {r.stderr}")
        actual = r.stdout.rstrip()
        assert actual, f"{key}: sortie vide"
        print(f"Exemple local exécuté : {key}\n{actual}")
        seen.add(key)
        prefix = prefix.replace("Sortie attendue · à vérifier à la compilation", "Sortie exécutée · calcul local")
        replacements.append((c.start(), c.end(), "\n\n"+prefix+html.escape(actual)+suffix))
    for start, end, value in reversed(replacements):
        text = text[:start]+value+text[end:]
    p.write_text(text, encoding="utf-8")
assert seen == {key for values in manifest.values() for key in values}, seen
for path in (root/"docs/assets/diagrams/jour-02").glob("*.svg"):
    ET.parse(path)
print(f"{len(seen)} exemples locaux exécutés ; sorties et SVG vérifiés.")
