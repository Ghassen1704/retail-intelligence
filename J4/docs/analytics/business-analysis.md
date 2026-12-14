# J4-04 — Analyses métier

## Analyse 1 — Comparaison des magasins
**Question métier :** quels magasins contribuent le plus au chiffre d'affaires net et comment les comparer sur la période disponible ?

**Données :** `gold/ventes_magasin_mois` lorsque disponible.  
**Méthode :** agréger le CA net par magasin sur la période observée, trier les magasins et représenter les principaux résultats. La quantité vendue est ajoutée si le champ est disponible.

**Interprétation attendue :** commenter les magasins en tête et en bas du classement, l'écart entre eux et la cohérence éventuelle entre CA et quantité. Les conclusions doivent être fondées sur les valeurs générées par le notebook.

**Limites :** le classement dépend de la période et des magasins présents. Sans données de coûts, stocks, fréquentation ou contexte local, il ne permet pas d'expliquer les causes ni de conclure sur la rentabilité.

## Analyse 2 — Contribution des catégories
**Question métier :** quelles catégories contribuent le plus au chiffre d'affaires annuel ?

**Données :** `gold/ventes_categorie_annee` lorsque disponible.  
**Méthode :** comparer le CA net par catégorie et par année, puis utiliser la part annuelle si le champ est présent ; sinon, le notebook calcule la part à partir du total de l'année observée.

**Interprétation attendue :** identifier les catégories dominantes et celles dont la contribution est plus faible. Vérifier si le classement est stable ou change selon l'année lorsque plusieurs années existent.

**Limites :** les catégories absentes du Gold ou exclues en amont ne sont pas représentées. Une part de CA n'est ni une part de marge ni une mesure de rentabilité.

## Analyse complémentaire — Évolution mensuelle
Si `mois`, `annee` et `ca_net` sont disponibles dans le Gold magasin-mois, le notebook produit une série temporelle du CA agrégé par mois. Elle permet de décrire les variations observées, mais ne démontre pas à elle seule une saisonnalité ou une causalité.
