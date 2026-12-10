# 09 · Développement assisté par IA

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 09 · B4C9</p>

<p class="de-title">09 · Développement assisté par IA</p>

<p class="de-lead">Utiliser Copilot ou Cursor pour produire du code testable, sans déléguer sa responsabilité.</p>

</div>

## 1. Le rôle de l'assistant

GitHub Copilot et Cursor peuvent expliquer un projet, proposer du code, aider à écrire des tests et analyser un diff. Un assistant peut néanmoins inventer des méthodes, oublier des cas limites ou introduire une régression. Le développeur reste responsable de la validation.

![Boucle de développement assisté](../../assets/diagrams/jour-03/dev.svg)

*Définir le contrat, proposer une modification, tester et relire avant acceptation.*

## 2. Exemple de demande

```text
Écris une fonction Python qui valide un retard annoncé.\nEntrée : entier ou flottant fini, positif ou nul.\nRejeter les booléens, les textes et les valeurs invalides.\nPropose des tests pour 0, 20, -1, True et NaN.\nExplique les modifications ; ne change aucun autre fichier.
```

Le prompt fixe la tâche, les entrées, les cas limites et le périmètre des modifications. Ne transmettez pas de secrets ou de données personnelles à un service non autorisé.

## 3. Code proposé et tests locaux

```python
import math

# Contrat : une valeur numérique finie et positive ou nulle.
def valide_retard(x):
    return (not isinstance(x, bool)
            and isinstance(x, (int, float))
            and math.isfinite(x) and x >= 0)

# Tester les cas attendus et les cas limites.
cas = [(0, True), (20, True), (-1, False),
       (True, False), (float("nan"), False), ("20", False)]
for entree, attendu in cas:
    assert valide_retard(entree) == attendu
print("6 tests réussis")
```

<div class="j2-console" data-j3-example="review">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>6 tests réussis</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `isinstance` | Vérifie le type attendu. |
| `math.isfinite` | Rejette NaN et les valeurs infinies. |
| `assert` | Fait échouer le test si le résultat diffère. |

**Interprétation.** Le code est un exemple écrit pour le cours, pas une sortie mesurée de Copilot ou Cursor. Les tests sont réellement exécutés. Six tests ne couvrent pas tous les risques.

## 4. Méthode de revue

Lisez le diff, vérifiez le contrat et les dépendances, exécutez les tests, contrôlez la sécurité et ne validez que les changements utiles. Utilisez l'assistant pour proposer des tests supplémentaires, mais gardez les tests métier indépendants de la génération.

[GitHub : revoir le code généré](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) · [Cursor : bonnes pratiques pour les agents](https://cursor.com/blog/agent-best-practices).

## Vérifier sa compréhension

??? question "Un assistant dit que tous les tests passent. Est-ce suffisant ?"
    Non. Exécutez les tests et examinez les modifications ainsi que les cas non couverts.

[Continuer →](../10-mlops/index.md){ .md-button .md-button--primary }
