# 07.1 · Anatomie et boucle agentique

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 07 · B4C9</p>

<p class="de-title">07.1 · Anatomie et boucle agentique</p>

<p class="de-lead">Identifier le rôle de chaque composant avant de coder.</p>

</div>

## 1. Les composants

| Terme | En langage simple | Exemple |
|---|---|---|
| Brain | Modèle qui propose une action | LLM |
| Tool | Fonction externe avec un contrat | Consulter un retard |
| État | Informations de l'exécution actuelle | Question et résultat d'outil |
| Mémoire | Informations conservées et réutilisées | Historique autorisé |
| Runtime | Programme qui fait tourner la boucle | Validation et exécution |
| Guardrail | Contrôle indépendant du modèle | Liste d'outils autorisés |

La mémoire de court terme correspond souvent à l'état de la tâche. Une mémoire persistante peut stocker certaines informations au-delà d'une session ; elle nécessite des règles de durée, de confidentialité et de suppression. Le RAG recherche des documents : ce n'est pas automatiquement la mémoire personnelle d'un agent.

![Brain, outils, runtime et mémoire](../../assets/diagrams/jour-03/anatomie.svg)

*Le retour de l'outil enrichit l'état de la boucle, sans modifier les poids du LLM.*

## 2. La boucle

1. Recevoir l'objectif et l'état.
2. Choisir la prochaine action ou une réponse.
3. Vérifier le contrat et les permissions.
4. Exécuter un outil autorisé.
5. Observer le résultat et mettre à jour l'état.
6. Recommencer si nécessaire, ou s'arrêter.

Le programme impose un nombre maximal d'itérations, un budget et des délais. Si une action sensible est proposée, il faut une validation humaine appropriée. Les traces utiles sont les appels, résultats, erreurs et décisions publiques ; on n'a pas besoin d'accéder au raisonnement privé du modèle.

## 3. Démonstration : état et outil local

```python
# Donnée métier fictive, disponible dans notre application.
def consulter_retard(train_id):
    return {"RI-42": 20}.get(train_id)

# L'état conserve uniquement les informations utiles à la tâche.
etat = {"train": "RI-42", "observations": []}
# Le runtime exécute l'outil et conserve son résultat.
retard = consulter_retard(etat["train"])
etat["observations"].append({"retard_min": retard})
print(etat)
```

<div class="j2-console" data-j3-example="etat">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>{'train': 'RI-42', 'observations': [{'retard_min': 20}]}</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `consulter_retard` | Fonction locale de lecture. |
| `etat` | Dictionnaire de travail de la tâche. |
| `append` | Ajoute le résultat observé. |

**Interprétation.** L'outil fournit un fait fictif. L'état le mémorise pour la suite. Cette démonstration isolée n'est pas un agent LLM.

## Vérifier sa compréhension

??? question "Qui doit contrôler si un outil est autorisé ?"
    Le runtime ou le backend, indépendamment de ce que demande le modèle.

[Continuer →](react.md){ .md-button .md-button--primary }
