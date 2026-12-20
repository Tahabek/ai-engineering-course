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


# TP1 : contrôler le contenu réellement compilé, pas seulement la présence de la page.
from html.parser import HTMLParser
class TP1Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.downloads = {}
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            attrs = dict(attrs)
            if 'download' in attrs:
                self.downloads[attrs['download']] = attrs.get('href', '')
tp = (site/'jour-01/tp1/index.html').read_text(encoding='utf-8')
assert 'De la donnée brute au pipeline exploitable' in tp, 'TP1: ancienne page ou contenu incomplet'
assert 'TP1_Rail_Intelligence.ipynb' in tp, 'TP1: lien notebook manquant'
assert 'Plan — à rédiger' not in tp, 'TP1: ancien contenu'
parser = TP1Links()
parser.feed(tp)
from urllib.parse import urlsplit, unquote
if (root/'docs/assets/downloads/jour-01/tp1/TP1_Rail_Intelligence_Etudiant.zip').is_file():
    assert '10 300' in tp and '27' in tp and '11 exercices' in tp, 'TP1 guidé : contenu incomplet'
    for forbidden in ['75 min', '75 MINUTES', '1 h 15', 'Barème indicatif', 'Temps cible', 'Durée indicative']:
        assert forbidden not in tp, f'TP1 : indication à retirer : {forbidden}'
    expected_downloads = ['TP1_Rail_Intelligence_Etudiant.zip','TP1_Rail_Intelligence.ipynb','railway_raw.csv','autocorrection.py','controles.json','dictionnaire.txt','requirements.txt','LISEZ_MOI.txt']
else:
    expected_downloads = ['railway_tp1_raw.csv', 'TP1_Rail_Intelligence.ipynb', 'verifier_tp1.py', 'requirements_tp1.txt']
for name in expected_downloads:
    assert name in parser.downloads, f'TP1: attribut download absent : {name}'
    href = unquote(urlsplit(parser.downloads[name]).path)
    assert href.endswith('/'+name), f'TP1: lien incorrect : {name}'
    assert (site/'assets/downloads/jour-01/tp1'/name).is_file(), f'TP1: fichier absent : {name}'
print(f'TP1 : contenu compilé et {len(expected_downloads)} liens de téléchargement vérifiés.')

# Verify that the ten colored progressive snapshots survived the Markdown build.
cleaning = (site/'jour-01/01-data-engineering/nettoyage/index.html').read_text(encoding='utf-8')
assert cleaning.count('class="de-history-table"') == 10, 'Nettoyage : tableaux progressifs absents'
for name in ['duplicate','station','invalid','mean','median','mode','future','extreme']:
    assert 'de-cell-'+name in cleaning, f'Nettoyage : couleur absente {name}'
print('Nettoyage : 10 tableaux progressifs et 8 familles de couleurs vérifiés.')

# Verify the actual rendered HTML contains inline geometry and colors, not just class names.
class CleaningTables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = 0
        self.colored = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get('class', '')
        style = a.get('style', '')
        if tag == 'table' and 'de-history-table' in classes.split():
            self.tables += 1
            assert 'min-width:780px' in style and 'border-spacing:0' in style, 'Tableau sans géométrie'
        if tag in ('td','th') and 'de-cell-' in classes:
            self.colored += 1
            assert 'background-color:#' in style and 'padding:10px 12px' in style, 'Cellule sans couleur ou espacement'
rendered = CleaningTables()
rendered.feed(cleaning)
assert rendered.tables == 10 and rendered.colored >= 60
print(f'Nettoyage : {rendered.tables} tableaux formatés et {rendered.colored} cellules colorées dans le HTML compilé.')


# TP2 : vérifier les téléchargements, le notebook et le guide de projet.
tp2 = (site/'jour-01/tp2/index.html').read_text(encoding='utf-8')
assert 'Des données préparées aux modèles prédictifs' in tp2 and 'Plan — à rédiger' not in tp2
p2 = TP1Links(); p2.feed(tp2)
for name in ['TP2_Rail_Intelligence_Etudiant.zip','TP2_Rail_Intelligence.ipynb','requirements.txt','LISEZ_MOI.txt']:
    assert name in p2.downloads and unquote(urlsplit(p2.downloads[name]).path).endswith('/'+name), name
    assert (site/'assets/downloads/jour-01/tp2'/name).is_file(), name
for forbidden in ['Barème indicatif', 'Durée indicative', 'Temps cible']:
    assert forbidden not in tp2, forbidden
assert 'Projet personnel' in (site/'projet/index.html').read_text(encoding='utf-8')
assert (site/'projet/cadrage/index.html').is_file() and (site/'projet/soutenance/index.html').is_file()
print('TP2 et projet personnel : pages et quatre téléchargements vérifiés.')

# Jour 2 : contrôle des liens de téléchargement et des laboratoires publiés.
tp3 = (site/'jour-02/tp3/index.html').read_text(encoding='utf-8')
assert 'Construire un assistant documentaire RAG' in tp3
p3 = TP1Links(); p3.feed(tp3)
for name in ['TP3_Rail_Intelligence_Etudiant.zip','TP3_Rail_Intelligence.ipynb','corpus.json','questions.json','rail_rag.py','requirements.txt','requirements_optionnel.txt','LISEZ_MOI.txt']:
    assert name in p3.downloads and unquote(urlsplit(p3.downloads[name]).path).endswith('/'+name), name
    assert (site/'assets/downloads/jour-02/tp3'/name).is_file(), name
for path, marker in [('04-generative-ai/generation','data-j2="temperature"'),('04-generative-ai/embeddings','data-j2="cosine"'),('06-rag/pipeline','data-j2="chunks"')]:
    assert marker in (site/'jour-02'/path/'index.html').read_text(encoding='utf-8'), path
assert (site/'assets/javascript/jour-02.js').is_file()
assert (site/'projet/integration/index.html').is_file()
print('Jour 2 : cours, trois simulations et huit téléchargements compilés.')

# Jour 2 : vérifier les consoles issues des exécutions locales.
for rel, ids in {"docs/jour-02/04-generative-ai/tokens.md":["tokens-mini"],"docs/jour-02/04-generative-ai/embeddings.md":["cosine"],"docs/jour-02/04-generative-ai/transformers.md":["attention"],"docs/jour-02/04-generative-ai/generation.md":["temperature"],"docs/jour-02/05-llm-engineering/prompts.md":["prompt"],"docs/jour-02/05-llm-engineering/structured.md":["pydantic"],"docs/jour-02/05-llm-engineering/tools.md":["dispatch"],"docs/jour-02/06-rag/pipeline.md":["split","langchain-split"],"docs/jour-02/06-rag/vecteurs.md":["chroma"],"docs/jour-02/06-rag/orchestration.md":["orchestration"],"docs/jour-02/06-rag/evaluation.md":["metrics"]}.items():
    page = site / (Path(rel).relative_to('docs').with_suffix('')/'index.html')
    rendered = page.read_text(encoding='utf-8')
    for key in ids:
        assert f'data-example="{key}"' in rendered, key
    assert 'Sortie exécutée · calcul local' in rendered, rel
print('Jour 2 : consoles locales exécutées et publiées.')

# Jour 3 : verifier les pages, les consoles calculees et l'archive TP4.
for rel,key in {"07-agentic-ai/boucle":"etat","07-agentic-ai/react":"react","07-agentic-ai/plan-execute":"plan","08-multi-agents/orchestration":"supervisor","09-ai-assisted-dev":"review","10-mlops/serving":"fastapi","10-mlops/monitoring":"monitoring"}.items():
    rendered = (site/'jour-03'/rel/'index.html').read_text(encoding='utf-8')
    assert f'data-j3-example="{key}"' in rendered and 'Sortie exécutée · calcul local' in rendered, rel
p4 = TP1Links(); p4.feed((site/'jour-03/tp4/index.html').read_text(encoding='utf-8'))
for name in ["TP4_Rail_Intelligence_Etudiant.zip","TP4_Rail_Intelligence.ipynb","service.py","client_tool.py","test_service.py","requirements.txt","LISEZ_MOI.txt"]:
    assert name in p4.downloads and unquote(urlsplit(p4.downloads[name]).path).endswith('/'+name), name
    assert (site/'assets/downloads/jour-03/tp4'/name).is_file(), name
assert (site/'projet/developpement/index.html').is_file()
print('Jour 3 : pages, consoles et telechargements compiles.')

# v0.6 : conserver le visuel isométrique et les schémas HD dans le site publié.
home = (site/'index.html').read_text(encoding='utf-8')
assert 'final-chip-svg' in home and 'Projet personnel' in home, 'Accueil: illustration ou parcours absent'
for name in ['ml', 'data', 'rag', 'agent']:
    assert (site/f'assets/diagrams/hd/pipeline-{name}-hd.webp').is_file(), name
formula = (site/'jour-01/02-machine-learning/fonctions-de-cout/index.html').read_text(encoding='utf-8')
assert formula.count('class="arithmatex"') >= 9, 'Formules mathématiques absentes'
print('Accueil isométrique, quatre images HD et formules compilées vérifiés.')

# v0.7: verify the supplied RAG illustration and the diagnostic figures in the compiled course.
for name in ['rag-citations', 'svm-trois-regimes', 'pca-reconstruction']:
    assert (site/f'assets/diagrams/hd/{name}.webp').is_file(), name
assert 'rag-citations.webp' in (site/'jour-02/06-rag/index.html').read_text(encoding='utf-8')
for name in ['regression-lineaire', 'regression-logistique', 'knn', 'decision-tree', 'random-forest', 'kmeans']:
    assert 'Étude complète' in (site/f'jour-01/02-machine-learning/{name}/index.html').read_text(encoding='utf-8'), name
print('RAG avec citations et diagnostics intégrés aux chapitres ML vérifiés.')

# v0.9 : chaque cas est illustré et suivi du diagnostic et des corrections.
for name in ['regression-lineaire','regression-logistique','knn','decision-tree','random-forest','kmeans']:
    page = (site/f'jour-01/02-machine-learning/{name}/index.html').read_text(encoding='utf-8')
    assert 'Correction à tester' in page and 'Réglages candidats' in page, name
    for case in ['sous','bon','sur']:
        figure = f'{name}-{case}.svg'
        assert figure in page and (site/'assets/diagrams/jour-01/ml'/figure).is_file(), figure
print('Trois représentations distinctes et remèdes par modèle vérifiés.')
