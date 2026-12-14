# J4-02 — Dictionnaire des KPI

Les champs exacts sont vérifiés par le notebook avant calcul. Les noms ci-dessous correspondent aux mesures attendues dans les jeux Gold du projet ; si un champ manque, le KPI concerné est marqué indisponible plutôt que reconstitué arbitrairement.

| KPI | Définition | Formule | Unité | Grain / filtres | Limites |
|---|---|---|---|---|---|
| Chiffre d'affaires net | Somme du CA net calculé dans Gold | `SUM(ca_net)` | unité monétaire du dataset | Période et dimensions présentes dans Gold | Ne pas assimiler à une marge ; aucun coût n'est supposé |
| Quantité vendue | Somme des quantités vendues | `SUM(quantite_vendue)` | unités | Même périmètre que le CA | Dépend de la définition de la quantité dans J3 |
| Nombre de lignes de vente | Somme du compteur de lignes Gold, si présent | `SUM(nb_lignes_vente)` | lignes | Grain de l'agrégat Gold | Ne correspond pas au nombre de tickets |
| Nombre de tickets | Somme de `nb_tickets`, uniquement si ce champ existe dans l'agrégat Gold et représente des tickets distincts au grain concerné | `SUM(nb_tickets)` | tickets | Agrégat Gold | Risque de double comptage si l'agrégat n'est pas additif |
| Panier moyen pondéré | CA net divisé par nombre de tickets valide | `SUM(ca_net) / SUM(nb_tickets)` | unité monétaire / ticket | Périmètre commun CA et tickets | Calculé uniquement si la définition et l'additivité du compteur sont confirmées |
| Part du CA par catégorie | Part du CA d'une catégorie dans le CA de son année | `ca_net_catégorie / CA_total_année × 100` | % | Catégorie × année | Dépend du périmètre complet des catégories présentes |

## Règles de calcul
- Aucun indicateur de marge n'est calculé sans coût d'achat.
- Aucun ticket n'est déduit du nombre de lignes.
- Les valeurs nulles et les colonnes réellement absentes sont signalées.
- Les unités monétaires sont celles du dataset ; aucune devise n'est convertie.
- Les périodes et dimensions sont celles présentes dans les tables effectivement lues.
