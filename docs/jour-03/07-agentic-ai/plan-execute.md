# 07.3 · Pattern 2 — Plan-and-Execute

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 07 · B4C9</p>

<p class="de-title">07.3 · Pattern 2 — Plan-and-Execute</p>

<p class="de-lead">Décomposer une tâche en étapes puis exécuter un plan contrôlé.</p>

</div>

## 1. Comprendre le pattern

Le planner propose un plan : une liste d'étapes, avec leurs objectifs et dépendances. L'executor réalise ensuite les étapes en vérifiant les résultats. Si une dépendance échoue, il faut arrêter ou réviser le plan, dans un budget limité.

**Exemple :** préparer un compte rendu de trajet nécessite de consulter le retard, retrouver la procédure, puis assembler les résultats. Ici, l'ordre général est connu à l'avance.

### Schéma de référence publié

<div style="background:#fff;border:1px solid #d5dce5;border-radius:10px;padding:12px;margin:12px 0;text-align:center;">
<a href="https://www.langchain.com/blog/planning-agents" target="_blank" rel="noopener noreferrer"><img src="https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbb030c588d5fac7b85a9b_plan-and-execute.png" alt="Illustration de référence du pattern Plan-and-Execute publiée par LangChain" style="display:block;max-width:100%;height:auto;margin:auto;" loading="lazy" referrerpolicy="no-referrer"></a>
</div>

*Source : The LangChain Team, Plan-and-Execute Agents, 13 février 2024. [Consulter la publication originale](https://www.langchain.com/blog/planning-agents) · [Ouvrir l'image originale](https://cdn.prod.website-files.com/65c81e88c254bb0f97633a71/69cbb030c588d5fac7b85a9b_plan-and-execute.png).*

**Comment lire le schéma ?** Le planner construit un plan composé d'étapes. L'executor réalise une étape en utilisant les outils disponibles. La replanification décide si le résultat suffit pour terminer ou si le plan doit être mis à jour. C'est cette séparation entre planification et exécution qui distingue le pattern de ReAct.

## 2. Exemple Python

Le planner suivant est simulé par une liste fixe. Un vrai planner LLM pourrait produire un plan structuré, puis le runtime le validerait avant de l'exécuter.

```python
# Étapes autorisées de notre application fictive.
def lire_retard(etat):
    return 20
def lire_procedure(etat):
    return "Consulter la fiche du trajet."
def synthetiser(etat):
    return f"{etat['retard']} min. {etat['procedure']}"

outils = {"retard": lire_retard,
          "procedure": lire_procedure, "synthese": synthetiser}

# Plan de démonstration, fixé avant l'exécution.
plan = ["retard", "procedure", "synthese"]
etat = {}

# Valider la longueur et les noms avant de lancer les étapes.
if len(plan) > 5 or any(p not in outils for p in plan):
    raise ValueError("Plan non autorisé")

# Exécuter dans l'ordre ; une exception arrête le traitement.
for etape in plan:
    fonction = outils[etape]
    etat[etape] = fonction(etat)
    print(etape, ":", etat[etape])
```

<div class="j2-console" data-j3-example="plan">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>retard : 20
procedure : Consulter la fiche du trajet.
synthese : 20 min. Consulter la fiche du trajet.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `plan` | Liste des étapes à exécuter. |
| `outils` | Contrat des fonctions disponibles. |
| `etat` | Résultats partagés entre les étapes. |
| `for etape` | Exécution séquentielle du plan. |

**Interprétation.** La synthèse utilise les résultats des étapes précédentes. Ce programme est un workflow déterministe qui illustre l'executor, pas un planner autonome. Une replanification réelle doit être limitée, puis revalidée.

## 3. ReAct ou Plan-and-Execute ?

| ReAct | Plan-and-Execute |
|---|---|
| Choisit l'action après chaque observation | Prépare plusieurs étapes avant de commencer |
| Adapté à l'exploration | Adapté aux tâches structurables |
| Peut consommer davantage de tours | Plan lisible et vérifiable |
| Risque de boucle | Risque de plan devenu obsolète |

## Vérifier sa compréhension

??? question "Un plan généré doit-il être exécuté sans contrôle ?"
    Non. Validez les outils, les dépendances, le budget et les autorisations.

[Continuer →](mcp.md){ .md-button .md-button--primary }
