# J4-10 — Dossier de simulation et statut des composants

## Parcours choisi
Parcours B — local / open source, conformément au travail réalisé dans le projet J3/J4.

## État des composants
| Composant | Statut | Preuve attendue / disponible |
|---|---|---|
| Ubuntu 22.04 sous WSL | Réalisé | `cat /etc/os-release` |
| Python / environnement virtuel J3 | Réalisé | `python --version`, `pip show pyspark` |
| PySpark local | Réalisé si notebook exécuté | Cellule Spark du notebook J4 |
| Silver Parquet J3 | Réalisé | Arborescence et lecture par le notebook |
| Gold Parquet J3 | Réalisé si jeux présents | Arborescence et lecture par le notebook |
| Analyses UC-08 | À exécuter dans l'environnement local | Notebook exécuté, CSV et PNG |
| ADLS Gen2 | Étudié / proposé | Schéma Azure cible |
| Azure Data Factory | Étudié / proposé | Description fonctionnelle |
| Synapse Studio / Spark / SQL | Étudié / proposé | Description fonctionnelle |
| MinIO, Iceberg, Trino, Nessie, Airflow | Options étudiées, non déclarées installées | Correspondance fonctionnelle |

## Limites de la simulation
Aucun déploiement Azure n'est revendiqué. Les schémas Azure représentent une architecture cible. Les ressources cloud, coûts réels, latences, politiques effectives RBAC/ACL et exécutions ADF/Synapse ne peuvent pas être prouvés sans accès à un abonnement et à l'environnement pédagogique.

## Justification
Le parcours local permet de démontrer le socle obligatoire : stockage par zones logiques, traitement PySpark, données Parquet, analyses reproductibles et visualisations. Les composants cloud sont documentés sans simuler une mise en production inexistante.
