# Sécurité : de l'entrée à l'action

## Modèle de menace

| Surface | Exemple | Protection |
|---|---|---|
| Données | Provenance douteuse, anomalies | Contrôler sources, schémas, intégrité |
| Entrées API | Champs invalides et surcharge | Validation, quotas, authentification |
| RAG | Instruction dans un document | Traiter le document comme donnée non fiable |
| Appels d'outils | Action hors permissions | Liste autorisée, contrôle serveur |
| Secrets | Clé exposée côté navigateur | Variables serveur, rotation et logs filtrés |
| Sorties | Texte faux ou dangereux | Vérification métier, contrôle humain |
| Dépendances | Composant vulnérable | Versions suivies, tests et mises à jour |

```mermaid
flowchart LR
 A[Entrée non fiable] --> B[Validation]
 B --> C[Modèle / RAG]
 C --> D[Demande d'action]
 D --> E{Politique serveur}
 E -->|Autorisé| F[Outil à droits limités]
 E -->|Refusé| G[Refus journalisé]
 F --> H[Résultat validé]
```

## Injection de prompt

Un document récupéré par un RAG peut inclure une phrase demandant de modifier le comportement du modèle. La présence de cette phrase ne donne aucun droit supplémentaire. L'application doit séparer données et instructions et contrôler réellement les opérations du côté serveur.

Les seules consignes données au LLM ne garantissent pas la sécurité. La validation des permissions, des arguments et des effets demeure une responsabilité du logiciel.

## Exemple de contrôle indépendant du LLM

```python
def execute_tool(name, arguments, permissions):
    if name not in permissions:
        return {"error": "outil_non_autorise"}
    if name == "consulter_retard":
        train = arguments.get("train", "")
        if not isinstance(train, str) or not train.isalnum():
            return {"error": "entree_invalide"}
        return {"train": train, "status": "simulation"}
    return {"error": "outil_inconnu"}

assert execute_tool("supprimer_dossier", {}, {"consulter_retard"})["error"]
assert execute_tool("consulter_retard", {"train": "A12"},
                    {"consulter_retard"})["status"] == "simulation"
```

Aucune action externe n'est exécutée ici. En production, le contrôle d'accès dépend de l'identité authentifiée de l'utilisateur et des permissions métier.

[Manipuler les permissions dans le laboratoire](../../laboratoires/agent.md)

## Contrat de sécurité du projet

Décrire les actifs, les frontières de confiance, les permissions, le stockage des clés et trois tests : entrée invalide, action refusée et panne du modèle. Prévoir un retour contrôlé sans révéler des secrets.
