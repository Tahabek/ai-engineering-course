# 06.1 · Documents, chunking et métadonnées

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 02 / PARTIE 06 · B4C9</p>

<p class="de-title">06.1 · Documents, chunking et métadonnées</p>

<p class="de-lead">Construire des extraits exploitables avant de les vectoriser.</p>

</div>

## 1. Ingérer les sources

### Qu'est-ce qu'un document pour un RAG ?

Ce peut être le texte d'un PDF, d'une page web ou d'une fiche interne. L'ingestion consiste à récupérer son texte et les informations qui permettent de l'identifier. Ces informations supplémentaires s'appellent des **métadonnées** : par exemple le nom du document, sa version, sa date ou sa section.

Pour notre assistant, un document fictif décrit les modalités de remboursement. Il est identifié par un code comme D03. Quand nous le découperons, chaque passage conservera ce code afin de retrouver le document d'origine.

Collectez uniquement les documents autorisés, retirez les éléments parasites et conservez source, section, version et date. Pour des PDF scannés, l'extraction de texte peut nécessiter un traitement supplémentaire. Dans le TP3, les documents sont des textes ferroviaires synthétiques, sans données personnelles.

## 2. Pourquoi découper ?

Imaginez un manuel de cent pages. Si la question porte uniquement sur les bagages, il n'est pas utile de transmettre toutes les pages au LLM. Nous divisons donc le document en petits passages appelés **chunks**. La taille d'un chunk peut être mesurée en mots, caractères ou tokens selon l'outil.

### Comprendre le recouvrement (overlap)

Si une information commence à la fin d'un chunk et se termine au début du suivant, un découpage sans recouvrement risque de séparer ces deux morceaux. L'overlap répète une partie du passage précédent dans le passage suivant. Observez les unités 5 et 6 qui se retrouvent dans les deux premières fenêtres du schéma.

Manipulez le simulateur : avec une taille de 6 et un recouvrement de 2, le début du chunk suivant avance de 4 unités. Si vous supprimez le recouvrement, les fenêtres ne partagent plus d'unités.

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

Avant d'utiliser une bibliothèque spécialisée, nous reproduisons l'idée avec une phrase découpée en mots. Le programme construit une liste de morceaux : chaque morceau est une chaîne de caractères. Les valeurs 6 et 2 sont choisies uniquement pour illustrer le mécanisme.



```python
# Découper un texte en fenêtres de mots avec recouvrement.
def split_words(text, size=6, overlap=2):
    # Vérifier que le pas entre les fenêtres restera strictement positif.
    if not 0 <= overlap < size:
        raise ValueError("0 <= overlap < size")
    # Transformer le texte en liste de mots.
    words = text.split()
    # Préparer la liste des passages à retourner.
    chunks = []
    # Avancer de size - overlap mots à chaque fenêtre.
    for start in range(0, len(words), size - overlap):
        # Extraire au maximum size mots depuis la position courante.
        part = words[start:start + size]
        # Ignorer un passage vide et reconstruire le texte.
        if part:
            chunks.append(" ".join(part))
        # Arrêter lorsque le dernier mot du document est couvert.
        if start + size >= len(words):
            break
    # Retourner tous les morceaux construits.
    return chunks

# Tester sur douze mots avec les paramètres par défaut.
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

LangChain propose des outils permettant de découper des documents sans réécrire soi-même l'algorithme. Dans cet exemple, nous conservons aussi la source et la version du document. Ces métadonnées accompagneront le texte jusqu'à la recherche et aux citations.

!!! tip "À retenir"
    Une taille trop petite peut perdre le sens ; une taille trop grande peut mélanger plusieurs sujets. Il n'existe pas de taille idéale universelle. Commencez avec un réglage simple et testez quelques questions.



```bash
python -m pip install langchain-text-splitters
```




```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
# Configurer la taille et le recouvrement en caractères.
splitter = RecursiveCharacterTextSplitter(chunk_size=350, chunk_overlap=60)
# Créer des documents LangChain en conservant la provenance.
docs = splitter.create_documents(
    ["Le train RI-42 a un retard annoncé de 20 minutes. "
     "Les informations du scénario sont fictives."],
    # Associer la source et la version au texte d'entrée.
    metadatas=[{"source":"RI-42", "version":"demo-1"}]
)
# Afficher le contenu et les métadonnées du premier passage.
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
