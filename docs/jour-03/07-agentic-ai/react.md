# 07.2 · Pattern 1 — ReAct

<div class="de-hero" markdown="1">

<p class="de-kicker">JOUR 03 / PARTIE 07 · B4C9</p>

<p class="de-title">07.2 · Pattern 1 — ReAct</p>

<p class="de-lead">Un agent adapte son action à ce qu'il vient d'observer.</p>

</div>

## 1. Comprendre le pattern

ReAct associe décision et action : au lieu de choisir toutes les opérations à l'avance, l'agent utilise les observations précédentes pour déterminer quoi faire ensuite. Si une information manque, il peut utiliser un outil. Si elle suffit, il termine.

**Exemple :** un voyageur demande si son train est fortement retardé. Le système consulte le retard. Si celui-ci est supérieur ou égal à 15 minutes, il peut consulter une procédure fictive ; sinon il répond avec la seule mesure.

### Schéma de référence publié

<div style="background:#fff;border:1px solid #d5dce5;border-radius:10px;padding:12px;margin:12px 0;text-align:center;">
<a href="https://react-lm.github.io/" target="_blank" rel="noopener noreferrer"><img src="https://react-lm.github.io/files/diagram.png" alt="Figure originale ReAct : Reason Only, Act Only et ReAct combinant les deux boucles" style="display:block;max-width:100%;height:auto;margin:auto;" loading="lazy" referrerpolicy="no-referrer"></a>
</div>

*Source : Shunyu Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models (ICLR 2023), site officiel des auteurs. [Consulter la publication originale](https://react-lm.github.io/) · [Ouvrir l'image originale](https://react-lm.github.io/files/diagram.png).*

**Comment lire le schéma ?** LM signifie Language Model (modèle de langage) et Env signifie environnement. À gauche, le modèle raisonne sans consulter d'outil. Au centre, les actions donnent lieu à des observations. À droite, ReAct combine les deux : le modèle s'appuie sur les observations de l'environnement pour orienter ses prochaines actions. Les traces de raisonnement représentées dans l'article décrivent le protocole de recherche historique ; une application moderne peut conserver uniquement les actions, résultats et états nécessaires.

## 2. Exemple Python sans clé API

Nous remplaçons ici le choix du LLM par une règle Python afin de rendre le pattern observable et reproductible. Dans un véritable agent ReAct, le modèle proposerait la prochaine action via un contrat d'outil, comme au Jour 2.

```python
# Deux outils fictifs, limités à des actions de lecture.
def retard():
    return 20
def procedure():
    return "Consulter la fiche du trajet (simulation)."

outils = {"retard": retard, "procedure": procedure}
etat = {}

# Politique déterministe pour simuler le choix du modèle.
def choisir_action(etat):
    if "retard" not in etat:
        return "retard"
    if etat["retard"] >= 15 and "procedure" not in etat:
        return "procedure"
    return "fin"

# Limiter la boucle à quatre décisions.
for tour in range(4):
    action = choisir_action(etat)
    if action == "fin":
        print("Réponse :", etat["retard"], "min.")
        break
    # Exécuter uniquement un outil connu.
    if action not in outils:
        raise ValueError("Outil interdit")
    etat[action] = outils[action]()
    print("Action :", action, "->", etat[action])
else:
    print("Arrêt : budget atteint.")
```

<div class="j2-console" data-j3-example="react">
<div class="j2-console-head"><span class="j2-console-dots"><i></i><i></i><i></i></span><strong>Console Python</strong><span class="j2-console-state">Sortie attendue · à vérifier à la compilation</span></div>
<pre><code>Action : retard -&gt; 20
Action : procedure -&gt; Consulter la fiche du trajet (simulation).
Réponse : 20 min.</code></pre>
</div>

**Documentation du code**

| Élément | Rôle |
|---|---|
| `choisir_action` | Simule la politique du modèle à partir de l'état. |
| `outils` | Liste des seules fonctions autorisées. |
| `etat[action]` | Conserve le résultat d'une action. |
| `range(4)` | Empêche une boucle illimitée. |

**Interprétation.** Avec un retard de 20 minutes, le deuxième outil est utilisé. Modifiez la valeur à 5 : il ne sera plus appelé. Le code montre l'adaptation sans appeler un LLM.

## 3. Quand le choisir ?

ReAct convient aux tâches où le prochain outil dépend d'une observation : rechercher, vérifier, corriger une demande. Il peut être moins prévisible qu'un workflow fixe. Fixez des limites et vérifiez les résultats.

!!! info "Relier à un vrai LLM"
    Remplacez la politique de démonstration par un choix structuré du modèle, validez les arguments et renvoyez les résultats d'outils dans l'historique. Le [Function Calling du Jour 2](../../jour-02/05-llm-engineering/tools.md) montre un appel réel. Ne rendez jamais la fonction d'exécution arbitraire.

Référence : [Yao et al., ReAct, ICLR 2023](https://arxiv.org/abs/2210.03629).

## Vérifier sa compréhension

??? question "Que faire si l'outil ne fournit pas l'information attendue ?"
    Mettre à jour l'état, décider d'une nouvelle action autorisée dans le budget ou s'abstenir.

[Continuer →](plan-execute.md){ .md-button .md-button--primary }
