# 06.1 · Documents, chunking et métadonnées

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.1 · Documents, chunking et métadonnées</p>

<p class="de-lead">Construire des extraits exploitables avant de les vectoriser.</p>

</div>

## 1. Ingérer les sources

Collectez uniquement les documents autorisés, retirez les éléments parasites et conservez source, section, version et date. Pour des PDF scannés, l'extraction de texte peut nécessiter un traitement supplémentaire. Dans le TP3, les documents sont des textes ferroviaires synthétiques, sans données personnelles.

## 2. Pourquoi découper ?

Un document long peut dépasser le contexte ou mélanger plusieurs sujets. Le chunking crée des extraits de taille raisonnable. L'overlap conserve une partie de la frontière entre extraits. Trop d'overlap répète les passages et peut remplir inutilement le contexte.


![Découpage de douze unités avec recouvrement](../../assets/diagrams/jour-02/chunking.svg)

*Découpage de douze unités avec recouvrement — illustration originale, données d'exemple fictives.*

<div class="j2-lab" data-j2="chunks">
<h3>Laboratoire de chunking</h3>
<p>Document fictif de 12 unités. Ajustez la taille et le recouvrement.</p>
<label>Taille : <output data-size-value>6</output><input type="range" min="3" max="8" value="6" data-size></label>
<label>Overlap : <output data-overlap-value>2</output><input type="range" min="0" max="5" value="2" data-overlap></label>
<div data-chunk-view class="j2-chunk-view"></div>
<p class="j2-result" data-result aria-live="polite"></p>
</div>

## 3. Exemple Python : découpage contrôlé



```python
def split_words(text, size=6, overlap=2):
    if not 0 <= overlap < size:
        raise ValueError("0 <= overlap < size")
    words = text.split()
    chunks = []
    for start in range(0, len(words), size - overlap):
        part = words[start:start + size]
        if part:
            chunks.append(" ".join(part))
        if start + size >= len(words):
            break
    return chunks

print(split_words("un deux trois quatre cinq six sept huit neuf dix onze douze"))
```

<div class="j2-console" data-example="split">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>['un deux trois quatre cinq six', 'cinq six sept huit neuf dix', 'neuf dix onze douze']</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `text.split()` | Découpe en mots. |
| `size` | Nombre maximal de mots par chunk. |
| `overlap` | Mots communs entre deux fenêtres successives. |
| `size - overlap` | Pas entre deux débuts de fenêtres. |
| `words[start:start + size]` | Extrait la fenêtre courante. |
| `break` | Arrête après avoir couvert la fin. |

**Interprétation.** Cinq et six sont présents dans les deux premiers chunks ; neuf et dix dans les deux derniers.



Résultat : « un … six », « cinq … dix », « neuf … douze ». Cet exemple compte des mots, pas des tokens. Les splitters réels choisissent une unité de mesure configurable.

## 4. LangChain : découpage récursif



```bash
python -m pip install langchain-text-splitters
```




```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
splitter = RecursiveCharacterTextSplitter(chunk_size=350, chunk_overlap=60)
docs = splitter.create_documents(
    ["Le train RI-42 a un retard annoncé de 20 minutes. "
     "Les informations du scénario sont fictives."],
    metadatas=[{"source":"RI-42", "version":"demo-1"}]
)
print(docs[0].page_content, docs[0].metadata)
```

<div class="j2-console" data-example="langchain-split">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Le train RI-42 a un retard annoncé de 20 minutes. Les informations du scénario sont fictives. {'source': 'RI-42', 'version': 'demo-1'}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `RecursiveCharacterTextSplitter` | Découpe en respectant les séparateurs autant que possible. |
| `chunk_size=350` | Taille cible maximale en caractères avec la fonction de longueur par défaut. |
| `chunk_overlap=60` | Recouvrement cible, variable selon le découpage. |
| `create_documents` | Crée des objets Document avec le texte et les métadonnées. |
| `page_content / metadata` | Accède au passage et à sa provenance. |

**Interprétation.** Le texte est plus court que 350 caractères : il reste dans un seul chunk avec ses métadonnées.



La taille et le recouvrement sont ici mesurés en caractères ; le splitter essaie de préserver les séparateurs. Les limites et valeurs adaptées se décident sur des questions représentatives.


## Vérifier sa compréhension

??? question "Que se passe-t-il si overlap est égal à la taille ?"
    Le pas devient nul dans le découpage à fenêtre fixe : il faut imposer overlap strictement inférieur à la taille.

[Continuer →](vecteurs.md){ .md-button .md-button--primary }
