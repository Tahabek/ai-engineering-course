"""Contrôle minimal des pages compilées et fichiers pédagogiques."""
from pathlib import Path
root = Path(__file__).resolve().parents[1]
site = root / 'site'
errors = []
for src in (root/'docs').rglob('*.md'):
    rel = src.relative_to(root/'docs')
    expected = site / (rel.with_suffix('.html') if rel.name == 'index.md' else rel.with_suffix('')/'index.html')
    if not expected.is_file():
        errors.append(str(expected.relative_to(root)))
for name in ['assets/labs/regression.html','assets/diagrams/logo.svg','assets/stylesheets/course.css','assets/javascript/pedagogy.js','assets/diagrams/parcours.svg']:
    if not (site/name).is_file(): errors.append(name)
if errors: raise SystemExit('Fichiers compilés absents :\n'+'\n'.join(errors))
print('Pages compilées et ressources principales présentes.')
