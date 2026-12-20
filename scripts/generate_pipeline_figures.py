"""Generate original high-resolution course diagrams. Requires Pillow and DejaVu Sans."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, sys
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1] / 'docs/assets/diagrams/hd'
OUT.mkdir(parents=True,exist_ok=True)
S=2
W,H=1440,930
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INK='#142b43'; MUT='#455e73'; TEAL='#0b827b'; BLUE='#366cc9'; PURPLE='#7958bd'; GOLD='#ad671f'
def font(n,b=False): return ImageFont.truetype(B if b else F,int(n*S))
def p(x):return int(x*S)
def coords(pts):return [(p(x),p(y)) for x,y in pts]
def box(x,y,w,h):return (p(x),p(y),p(x+w),p(y+h))
def rect(x,y,w,h,fill,outline=None,r=14,width=1):d.rounded_rectangle(box(x,y,w,h),radius=p(r),fill=fill,outline=outline,width=p(width))
def line(pts,fill,width=3):d.line(coords(pts),fill=fill,width=p(width),joint='curve')
def text(x,y,s,n=23,color=INK,b=False,anchor=None):d.text((p(x),p(y)),s,font=font(n,b),fill=color,anchor=anchor)
def arrow(pts,color=BLUE,width=4):
    line(pts,color,width);(x0,y0),(x1,y1)=pts[-2:];a=math.atan2(y1-y0,x1-x0)
    d.polygon(coords([(x1,y1),(x1-13*math.cos(a-.5),y1-13*math.sin(a-.5)),(x1-13*math.cos(a+.5),y1-13*math.sin(a+.5))]),fill=color)
def icon(kind,x,y,c):
    # crisp architectural illustrations: pseudo-isometric top and right faces
    if kind=='db':
        d.ellipse(box(x,y+31,65,21),fill='#dce7f1',outline=c,width=p(2))
        d.rectangle(box(x,y+11,65,31),fill='#e8f0f9')
        line([(x,y+11),(x,y+42)],c,2);line([(x+65,y+11),(x+65,y+42)],c,2)
        d.ellipse(box(x,y,65,22),fill='#c9dcee',outline=c,width=p(2))
        d.arc(box(x,y+17,65,22),0,180,fill=c,width=p(2))
    elif kind=='table':
        rect(x,y,68,53,'#eaf0f9',c,r=5,width=2)
        d.rectangle(box(x+1,y+1,66,13),fill=c)
        for i in (18,34,50):line([(x+i,y+14),(x+i,y+52)],'#9cb0c4',1)
        for j in (27,39):line([(x+1,y+j),(x+67,y+j)],'#9cb0c4',1)
    elif kind=='model':
        for a,b in [((0,10),(34,0)),((0,10),(34,26)),((0,40),(34,26)),((0,40),(34,52)),((34,0),(68,26)),((34,26),(68,26)),((34,52),(68,26))]:
            line([(x+a[0],y+a[1]),(x+b[0],y+b[1])],c,2)
        for a,b in [(0,10),(0,40),(34,0),(34,26),(34,52),(68,26)]:
            d.ellipse(box(x+a-5,y+b-5,10,10),fill=c)
    elif kind=='chart':
        line([(x,y),(x,y+49),(x+68,y+49)],c,2)
        for i,v in enumerate([20,31,42]):rect(x+10+19*i,y+49-v,12,v,c,r=2)
    elif kind=='doc':
        rect(x+7,y,48,57,'#e8eff8',c,r=5,width=2)
        for j in (15,27,39):line([(x+17,y+j),(x+45,y+j)],c,2)
    elif kind=='shield':
        d.polygon(coords([(x+33,y),(x+63,y+12),(x+60,y+36),(x+33,y+57),(x+6,y+36),(x+3,y+12)]),fill='#e8f0f9',outline=c,width=p(2))
        line([(x+19,y+27),(x+29,y+36),(x+48,y+16)],c,4)
    elif kind=='tool':
        d.polygon(coords([(x+4,y+12),(x+35,y),(x+66,y+12),(x+35,y+25)]),fill='#cbddec',outline=c,width=p(2))
        d.polygon(coords([(x+4,y+12),(x+35,y+25),(x+35,y+57),(x+4,y+42)]),fill='#edf3f9',outline=c,width=p(2))
        d.polygon(coords([(x+35,y+25),(x+66,y+12),(x+66,y+42),(x+35,y+57)]),fill='#adcae0',outline=c,width=p(2))
    else:
        rect(x,y,68,53,'#eaf0f9',c,r=8,width=2)
        text(x+34,y+26,'API',17,c,True,'mm')
def card(x,y,w,h,title,lines,kind='table',c=BLUE):
    rect(x+4,y+6,w,h,'#dbe5ed',r=17)
    rect(x,y,w,h,'#ffffff','#c4d2df',r=17,width=2)
    rect(x+18,y+18,82,72,'#eaf1f8',r=11);icon(kind,x+25,y+27,c)
    n=26
    while d.textlength(title,font=font(n,True))>p(w-36):n-=1
    text(x+18,y+108,title,n,INK,True)
    for i,t in enumerate(lines):text(x+18,y+145+i*29,t,21,MUT)
def band(y,label,desc,color):
    rect(36,y,1368,58,'#e8eff5',r=10)
    rect(36,y,10,58,color,r=4)
    text(55,y+17,label,23,color,True)
    text(465,y+17,desc,22,MUT)
def begin(title,subtitle):
    global im,d
    im=Image.new('RGB',(W*S,H*S),'#f4f7fa');d=ImageDraw.Draw(im)
    d.rectangle(box(0,0,W,136),fill='#101f33')
    # quiet technical grid in the header
    for i in range(990,1440,37):line([(i,0),(i-95,136)],'#253b53',1)
    text(42,25,title,45,'#f2f7ff',True);text(44,91,subtitle,22,'#adc7dd')
def finish(name,foot):
    rect(36,850,1368,54,'#e4edf4',r=10);text(55,866,foot,20,INK,True)
    im.save(OUT/Path(name).with_suffix('.webp'),lossless=True,method=6)
def row(y, items, positions=(36,385,734,1083),w=321,h=213,direction="right"):
    for i,(title,lines,kind,c) in enumerate(items):
        card(positions[i],y,w,h,title,lines,kind,c)
        if i and direction!="none":
            points=[(positions[i-1]+w+4,y+h/2),(positions[i]-8,y+h/2)]
            arrow(points if direction=="right" else points[::-1],c)
# ML: true flow, split before learning, evaluate with unseen data and reuse same pipeline.
begin('Machine Learning — de la donnée à la décision','Deux phases distinctes : apprendre sur le passé, puis prédire sur de nouvelles entrées.')
band(160,'ENTRAÎNEMENT','Le test final est isolé dès la séparation.',BLUE)
row(235,[('Données historiques',['Sources + cible connue','Contrat et qualité'],'db',BLUE),('Séparer',['Train / validation / test','Aucune fuite'],'table',BLUE),('Apprendre',['Prétraitement + modèle','Ajustés sur train'],'model',PURPLE),('Évaluer',['Validation : réglages','Test : score final'],'chart',TEAL)])
band(495,'INFÉRENCE','Les paramètres sont figés ; aucune nouvelle étape fit.',TEAL)
row(570,[('Nouvelle observation',['Entrée métier brute','Schéma validé'],'doc',TEAL),('Transformer',['Même préprocesseur','Déjà ajusté'],'tool',TEAL),('Prédire',['Modèle versionné','Inférence uniquement'],'model',PURPLE),('Application',['API • résultat • tests','Journaliser et suivre'],'api',TEAL)])
finish('pipeline-ml-hd.png','Exemple : prédire un retard avant le départ, puis réévaluer si la distribution des données évolue.')
# Data: explicit train branch and validation/test locked.
begin('Data Engineering — construire un pipeline fiable','Séparer les ensembles avant toute transformation apprise ; réutiliser les paramètres obtenus.')
band(160,'PRÉPARER','Les règles fixes précèdent la séparation ; les statistiques sont apprises sur train.',BLUE)
row(235,[('Acquérir',['CSV, API, SQL','Provenance + contrat'],'db',BLUE),('Auditer',['Types, anomalies','Règles déterministes'],'table',BLUE),('Séparer',['Train / val / test','Chronologie si utile'],'tool',PURPLE),('Ajuster sur train',['Médiane, scaler','Encodeur catégoriel'],'model',TEAL)])
band(495,'TRANSFORMER','Le préprocesseur appris sur train produit la même représentation pour tous.',TEAL)
row(570,[('Train',['transform après fit','Entraîner le modèle'],'table',BLUE),('Validation',['transform seulement','Choisir les réglages'],'table',PURPLE),('Test',['transform seulement','Évaluation finale'],'chart',GOLD),('Inférence',['transform seulement','Nouvelle entrée'],'api',TEAL)],direction='none')
finish('pipeline-data-hd.png','Prétraitement numérique : imputation → scaling. Catégoriel : imputation → one-hot.')
# RAG 
begin('RAG Engineering — rechercher avant de générer','Deux flux reliés par un index vectoriel : construction du corpus puis réponse à une question.')
band(160,'INDEXATION','Les documents deviennent des passages indexés.',BLUE)
row(235,[('Documents',['PDF, pages, textes','Sources autorisées'],'doc',BLUE),('Chunking',['Passages courts','Métadonnées + IDs'],'table',BLUE),('Embeddings',['Vecteurs des chunks','Même modèle de calcul'],'model',PURPLE),('Index vectoriel',['Vecteurs + références','Recherche de similarité'],'db',TEAL)])
band(495,'REQUÊTE','La recherche choisit les passages ; le LLM produit une réponse contextualisée.',TEAL)
row(570,[('Question',['Embedding requête','Même modèle'],'doc',BLUE),('Retrieval',['Top-k / seuil / tri','Lire l’index vectoriel'],'db',TEAL),('Contexte + LLM',['Passages + consignes','Générer sans réentraîner'],'model',PURPLE),('Réponse',['Citer les sources','Abstention si doute'],'doc',TEAL)])
arrow([(1404,340),(1420,340),(1420,561),(545,561),(545,570)],TEAL,3)
finish('pipeline-rag-hd.png','Évaluer séparément la pertinence des passages et la fidélité de la réponse aux sources.')
# Agent: direct pipeline with feedback across rows.
begin('Agentic AI — boucle de décision contrôlée','Le logiciel orchestre le modèle, valide les demandes d’outils et limite les actions.')
band(160,'DÉCIDER','État courant, objectif, mémoire autorisée et outils disponibles.',BLUE)
row(235,[('Demande',['Objectif + contexte','Utilisateur identifié'],'doc',BLUE),('État / mémoire',['Historique pertinent','Budget et contraintes'],'db',BLUE),('LLM / politique',['Proposer une action','Sortie structurée'],'model',PURPLE),('Contrôle serveur',['Permissions + schéma','Confirmation si besoin'],'shield',TEAL)])
band(495,'AGIR ET OBSERVER','L’environnement rend un résultat ; la boucle continue seulement si nécessaire.',TEAL)
row(570,[('Nouvelle décision',['Si tâche incomplète','Budget non épuisé'],'model',PURPLE),('Observation',['Résultat de l’outil','Mettre à jour l’état'],'doc',BLUE),('Outil autorisé',['API / base / calcul','Effet vérifié'],'tool',TEAL),('Décision serveur',['Autoriser ou refuser','Journaliser les actions'],'shield',TEAL)],direction='left')
arrow([(1404,340),(1420,340),(1420,676),(1404,676)],TEAL,3)
arrow([(36,676),(18,676),(18,470),(545,470),(545,448)],PURPLE,3)
finish('pipeline-agent-hd.png','Arrêt explicite : résultat suffisant, refus, erreur contrôlée ou nombre maximal d’itérations.')
