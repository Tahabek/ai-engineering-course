#!/usr/bin/env python3
"""Téléchargement facultatif des photographies libres de la partie ML."""
from pathlib import Path
import hashlib, urllib.request, urllib.parse, sys
ROOT=Path(__file__).resolve().parents[1]
ITEMS=[('regression-lineaire.md', 'maison', 'Typical_US_house.jpg', 'Maison individuelle', 'PxHere, CC0'), ('regression-logistique.md', 'bibliotheque', 'Library_books_1.jpg', 'Livres de bibliothèque', 'Hussy~B, CC0'), ('knn.md', 'pomme', 'Apple_(1).jpg', 'Pomme rouge', 'Renee Comet / NCI, domaine public'), ('decision-tree.md', 'terrain', 'School_football_pitch.jpg', 'Terrain de football', 'NikosLikomitros, CC0'), ('random-forest.md', 'terrain', 'School_football_pitch.jpg', 'Terrain de football', 'NikosLikomitros, CC0'), ('kmeans.md', 'chariot', 'Shopping_cart.jpg', 'Chariot de courses', 'Guanaco, CC0')]
for page,key,file,alt,credit in ITEMS:
    p=ROOT/'docs/jour-01/02-machine-learning'/page
    dest=ROOT/'docs/assets/images/jour-01/ml'/(key+'.jpg')
    marker='<!-- ae-photo:'+key+' -->'
    s=p.read_text(encoding='utf-8')
    if marker not in s: print('Page sans emplacement prévu :',page); continue
    if not dest.is_file():
        h=hashlib.md5(file.encode()).hexdigest()
        url=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(file)}'
        try:
            request=urllib.request.Request(url,headers={'User-Agent':'AI-Engineering-Education/1.0 (course materials; Wikimedia Commons attribution)'})
            with urllib.request.urlopen(request,timeout=20) as response:
                data=response.read(12*1024*1024+1)
            if not data.startswith(b'\xff\xd8\xff') or not data.endswith(b'\xff\xd9') or len(data)>12*1024*1024: raise ValueError('JPEG invalide ou trop volumineux')
            dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        except Exception as exc:
            print('Photo indisponible :',key,exc); continue
    image=f'![{alt}](../../assets/images/jour-01/ml/{key}.jpg)'
    if image not in s:
        backup=ROOT.parent/'sauvegarde-photos-ml'/page;backup.parent.mkdir(exist_ok=True)
        if not backup.exists(): backup.write_text(s,encoding='utf-8')
        p.write_text(s.replace(marker,marker+'\n\n'+image,1),encoding='utf-8')
    print('Photo intégrée :',page)
