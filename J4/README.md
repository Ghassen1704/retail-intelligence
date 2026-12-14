# J4 — Retail Intelligence Platform

**IPSSI | TP Jour 4 | UC-08 + UC-07 | Parcours B : local / open source**

## Objet
Ce dossier regroupe les livrables obligatoires J4-01 à J4-11. Il prolonge les traitements du Jour 3 : il ne reconstruit pas la plateforme et ne crée pas de résultats fictifs.

## Démarrage rapide (WSL Ubuntu)
Depuis le dossier du projet qui contient `J3/` :

```bash
source J3/.venv/bin/activate
python -m pip show pyspark pandas matplotlib
jupyter lab
```

Ouvrir `J4_Retail_Intelligence/analytics/notebooks/TP4_Retail_Intelligence.ipynb`, puis exécuter **Kernel > Restart Kernel and Run All Cells**.

Le notebook recherche automatiquement `J3/resultats/` dans le répertoire courant et ses parents. Si le dossier J3 se trouve ailleurs, modifier `PROJECT_ROOT` dans la première cellule de configuration.

## Résultats produits
Le notebook écrit les tableaux CSV dans `analytics/outputs/` et les graphiques PNG dans `analytics/visualizations/`. Il affiche également les résultats dans le notebook. Les valeurs sont calculées à partir des fichiers Parquet réellement présents.

## Livrables inclus
| Code | Fichier / contenu |
|---|---|
| J4-01 | `docs/analytics/inventory.md` + inventaire technique généré par le notebook |
| J4-02 | `docs/analytics/kpi-dictionary.md` |
| J4-03 | Notebook : statistiques descriptives + exports |
| J4-04 | Notebook + `docs/analytics/business-analysis.md` |
| J4-05 | Deux graphiques minimum générés par le notebook |
| J4-06 | `docs/analytics/decision-synthesis.md` à compléter avec les valeurs calculées |
| J4-07 | `azure/architecture/azure-target.mmd` |
| J4-08 | `docs/cloud/adls-organization.md` |
| J4-09 | `docs/cloud/security-matrix.md` |
| J4-10 | `azure/simulation/status.md` et `azure/evidence/README.md` |
| J4-11 | Ce README |

## Statut honnête des réalisations
- **Réalisé localement** : lecture des jeux Parquet J3, calculs PySpark, analyses et graphiques lorsque le notebook est exécuté.
- **Étudié / proposé** : architecture Azure cible, ADLS Gen2, Azure Data Factory et Synapse Analytics.
- **Non revendiqué** : aucun compte, conteneur ADLS, pipeline ADF ou workspace Synapse n'est déclaré comme déployé.
- Iceberg, MinIO, Trino, Nessie/Hive Metastore et Airflow sont présentés comme options étudiées, pas comme installations effectuées.

## Avant remise
1. Exécuter le notebook dans l'environnement J3.
2. Vérifier qu'il se termine sans erreur.
3. Vérifier les deux PNG et les CSV générés.
4. Compléter `docs/analytics/decision-synthesis.md` avec les chiffres réellement affichés.
5. Ajouter dans `azure/evidence/` les captures d'écran réelles de l'exécution locale (Jupyter, résultats, graphiques). Ne pas créer de fausses captures Azure.
6. Remettre le dossier J4 avec les livrables et, si demandé, le notebook exécuté avec ses sorties.
