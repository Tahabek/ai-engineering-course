# Validation réalisée — v0.3.0

- 72 pages Markdown référencées, sans doublon ni lien Markdown relatif manquant détecté par le contrôle statique.
- Ressources locales déclarées et noms de fichiers sensibles simples contrôlés. Ce contrôle ne remplace pas un audit des secrets.
- Syntaxe des scripts shell validée avec `bash -n`.
- Laboratoire de régression exécuté dans Chromium à partir du HTML : coût initial 71, après 1 itération 6,028, après 200 itérations 0,476 (données simulées, taux 0,025). Réinitialisation, lancement/pause et absence de débordement horizontal à 390 px vérifiés. Aucun message d'erreur JavaScript observé pendant ces tests.
- Non vérifié : installation et compilation Zensical, rendu complet du thème, affichage MathJax/Mermaid et navigation du site généré, déploiement GitHub réel. Le paquet Zensical n'est pas disponible dans l'environnement de validation utilisé ici. Les scripts prévus exécutent les contrôles correspondants après installation sur Ubuntu ou sur GitHub Actions.
- Non réalisé : création des dépôts sur le compte de l'auteur, validation des droits de publication et des modalités scolaires, rédaction des chapitres.
