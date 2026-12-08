from pathlib import Path
import re, yaml
root = Path(__file__).resolve().parents[1]
class ConfigLoader(yaml.SafeLoader):
    pass
ConfigLoader.add_multi_constructor('tag:yaml.org,2002:python/name:', lambda loader, suffix, node: suffix)
config = yaml.load((root/'mkdocs.yml').read_text(), Loader=ConfigLoader)
docs = root/'docs'
def flatten(node):
    if isinstance(node, str): yield node
    elif isinstance(node, list):
        for child in node: yield from flatten(child)
    elif isinstance(node, dict):
        for child in node.values(): yield from flatten(child)
errors=[]
for p in flatten(config['nav']):
    if not (docs/p).is_file(): errors.append('Navigation : '+p)
for p in docs.rglob('*.md'):
    for link in re.findall(r'\]\(([^ )]+)\)',p.read_text()):
        if '://' in link or link.startswith('#'): continue
        link=link.split('#')[0]
        if link and not (p.parent/link).exists(): errors.append(f'{p.relative_to(root)} : {link}')
if errors: raise SystemExit('\n'.join(errors))
print(f'Navigation et liens relatifs vérifiés : {len(list(docs.rglob("*.md")))} pages.')

paths=list(flatten(config['nav']))
assert len(paths)==len(set(paths)), 'Entrée de navigation dupliquée'
assert set(paths)=={x.relative_to(docs).as_posix() for x in docs.rglob('*.md')}, 'Pages Markdown absentes de la navigation'
for asset in config.get('extra_css', []) + config.get('extra_javascript', []):
    if '://' not in asset: assert (docs/asset).is_file(), asset
for f in docs.rglob('*'):
    if f.is_file() and (f.name.startswith('.env') or f.suffix in {'.pem','.key'} or {'private','corriges'} & set(f.relative_to(docs).parts)):
        raise SystemExit(f'Fichier à exclure du site : {f}')
print('Navigation exhaustive, ressources locales et contrôle élémentaire de confidentialité : OK.')
