# J4-01 — Inventaire analytique

## Périmètre
Les analyses J4 réutilisent les données produites au Jour 3. Les fichiers sources sont les Parquet présents dans `J3/resultats/silver/` et `J3/resultats/gold/`. Le notebook constitue la preuve de l'inventaire effectivement détecté : il affiche le chemin, le format, le nombre de lignes, les colonnes et les types disponibles.

## Jeux ciblés
| Jeu | Zone | Rôle analytique | Granularité attendue à vérifier |
|---|---|---|---|
| `store_sales` | Silver | Détail des ventes ; statistiques et contrôles de granularité | Ligne de vente / article vendu sur un ticket, selon le schéma réel |
| `ventes_magasin_mois` | Gold | Performance des magasins dans le temps | Magasin × mois × année |
| `ventes_categorie_annee` | Gold | Contribution des catégories | Catégorie × année |

Les deux jeux Gold ne sont utilisés que s'ils existent et si leurs colonnes nécessaires sont présentes. Le notebook signale les absences et ne fabrique aucune colonne.

## Provenance et qualification
- Source métier : benchmark synthétique TPCx-BB utilisé dans le projet pédagogique.
- Provenance technique : résultats Silver/Gold du pipeline du Jour 3.
- Format observé : Parquet.
- Qualité : reprendre les contrôles et rejets du rapport qualité J3 (`J3/resultats/quality/rapport_qualite.csv` si présent).
- Les données complémentaires éventuelles doivent être identifiées séparément et ne doivent pas être présentées comme des données natives TPCx-BB.

## Granularité et précautions
`store_sales` est un détail de ventes et non nécessairement une table de tickets. Une somme de lignes ne doit donc pas être interprétée comme un nombre de tickets. Les KPI de tickets ou de panier moyen ne sont calculés que si un champ de comptage de tickets agrégé est effectivement disponible et si sa définition est confirmée dans le jeu Gold. Une jointure n'est pas nécessaire aux analyses retenues ; aucune relation n'est supposée sans vérification des clés.
