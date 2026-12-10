# 08.1 · Pattern 3 — Superviseur et orchestration

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 08 · B4C9</p>

<p class="de-title">08.1 · Pattern 3 — Superviseur et orchestration</p>

<p class="de-lead">Coordonner des spécialistes sans perdre le contrôle des résultats.</p>

</div>

## 1. Exemple de responsabilités

| Spécialiste | Mission | Résultat attendu |
|---|---|---|
| Prédiction | Consulter un modèle | Retard estimé |
| Documentation | Chercher les procédures | Extrait avec source |
| Contrôle | Vérifier les champs et références | Statut |
| Superviseur | Coordonner et synthétiser | Réponse contrôlée |

### Schéma de référence publié

<div style="background:#fff;border:1px solid #d5dce5;border-radius:10px;padding:12px;margin:12px 0;text-align:center;">
<a href="https://github.com/langchain-ai/langgraph-supervisor-py" target="_blank" rel="noopener noreferrer"><img src="https://raw.githubusercontent.com/langchain-ai/langgraph-supervisor-py/main/static/img/supervisor.png" alt="Figure LangGraph : superviseur, agents spécialisés, délégation et retour du résultat" style="display:block;max-width:100%;height:auto;margin:auto;" loading="lazy" referrerpolicy="no-referrer"></a>
</div>

*Source : LangChain, Inc., LangGraph Multi-Agent Supervisor, illustration du dépôt MIT (architecture de référence ; dépôt archivé en 2026). [Consulter la publication originale](https://github.com/langchain-ai/langgraph-supervisor-py) · [Ouvrir l'image originale](https://raw.githubusercontent.com/langchain-ai/langgraph-supervisor-py/main/static/img/supervisor.png).*

**Comment lire le schéma ?** À gauche, le superviseur est relié à deux spécialistes, recherche et calcul. À droite, le superviseur transmet une tâche à un agent (handoff), puis récupère son résultat (agent output). Le zoom montre qu'un spécialiste peut lui-même utiliser un LLM et des outils. Le schéma illustre le pattern, pas une obligation d'utiliser cette ancienne bibliothèque.

## 2. Démonstration locale

Les spécialistes sont ici des fonctions simulées et non des agents LLM. Nous étudions le contrat de délégation et la vérification des résultats. Dans une version agentique, chaque spécialiste pourrait avoir son propre modèle, ses instructions et ses outils autorisés.

```python
# Spécialiste prédiction : renvoie une donnée fictive.
def prediction(train_id):
    return {"train_id": train_id, "retard_min": 20}

# Spécialiste documentaire : renvoie un extrait et son origine.
def documentation():
    return {"source": "D01", "texte": "Consulter la fiche du trajet."}

# Contrôle de forme (ne garantit pas l'exactitude des faits).
def controle(p, d):
    return p["retard_min"] >= 0 and d["source"] == "D01"

# Le superviseur délègue, collecte et vérifie.
p = prediction("RI-42")
d = documentation()
if controle(p, d):
    print("Prédiction :", p["retard_min"], "min")
    print("Conseil :", d["texte"], "[" + d["source"] + "]")
else:
    print("Résultat non exploitable.")
```

<div class="j2-console" data-j3-example="supervisor">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Prédiction : 20 min
Conseil : Consulter la fiche du trajet. [D01]</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `prediction` | Contrat du spécialiste prédictif. |
| `documentation` | Contrat du spécialiste documentaire. |
| `controle` | Contrôle élémentaire des champs. |
| `if controle` | La synthèse dépend du contrôle. |

**Interprétation.** Chaque résultat est structuré et la synthèse reste sous contrôle du superviseur. Ce petit workflow ne prouve pas qu'un système multi-agents est meilleur qu'un agent unique.

## 3. Les trois patterns : choisir le plus simple qui fonctionne

| Pattern | Quand le choisir | Limite principale |
|---|---|---|
| ReAct | Actions dépendant des observations | Nombre de tours |
| Plan-and-Execute | Tâches décomposables et ordonnées | Plan à revalider si l'état change |
| Supervisor | Missions réellement distinctes | Coordination et coût |

Il n'existe pas de meilleur pattern universel. Évaluez l'exactitude, les appels d'outils réussis, la latence et le coût ; comparez à un workflow ou à un agent plus simple. Donnez des accès minimaux à chaque composant et demandez une validation humaine avant les actions sensibles.

[Lecture complémentaire : Building effective agents](https://www.anthropic.com/research/building-effective-agents).

## Vérifier sa compréhension

??? question "Que faire si deux spécialistes se contredisent ?"
    Vérifier leurs sources et leur contrat ; s'abstenir ou demander une validation si le conflit persiste.

[Continuer →](../09-ai-assisted-dev/index.md){ .md-button .md-button--primary }
