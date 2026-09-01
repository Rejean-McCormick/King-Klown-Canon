# Contribuer au canon

1. **Ne pas modifier `GENERATED/` à la main.**
2. Toute correction du créateur devient d'abord une décision dans `DECISIONS/`.
3. Mettre ensuite à jour le seul document canonique qui porte le concept.
4. Ajouter/mettre à jour les claims atomiques dans `DATA/claims.json`.
5. Conserver une ancienne formulation importante dans `CANON/16_SUPERSEDED.md` plutôt que de l'effacer de l'histoire.
6. Ajouter une source au `CORPUS/` seulement si elle apporte de la provenance utile ; éviter les doublons binaires.
7. Exécuter `python tools/build_all.py` puis `python tools/lint_canon.py`.

## Test de bonne granularité

Créer un nouveau fichier canonique seulement si le concept :

- a plusieurs invariants propres ;
- possède des contradictions ou distinctions à protéger ;
- est régulièrement interrogé séparément.

Sinon, ajouter une section au document canonique existant.
