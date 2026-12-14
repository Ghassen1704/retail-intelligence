# J4-07 / J4-10 — Services Azure et correspondance locale

| Fonction | Azure étudié | Parcours local retenu / équivalent fonctionnel | Limites |
|---|---|---|---|
| Stockage objet / Data Lake | ADLS Gen2 | Répertoires locaux du projet ; MinIO possible mais non déployé | Le disque local n'offre pas la disponibilité, l'élasticité ou la gestion cloud d'ADLS |
| Organisation hiérarchique | HNS + conteneurs + ACL | Arborescence `J3/resultats/{silver,gold}` et permissions Linux | Les ACL Linux ne sont pas strictement équivalentes aux ACL ADLS |
| Ingestion et orchestration | Azure Data Factory | Scripts Python/Shell ; Airflow possible mais non installé | ADF fournit des connecteurs et un service managé intégré |
| Traitement distribué | Synapse Spark Pools | Apache Spark / PySpark local | Ressources et montée en charge limitées par la machine |
| Requêtes analytiques | Synapse SQL (serverless ou dédié selon besoin) | Spark SQL ; Trino possible mais non installé | Synapse SQL et Trino diffèrent par leur architecture et leur modèle de service |
| Format de fichiers | Parquet | Parquet | Parquet est un format de fichier, pas une table transactionnelle |
| Format de table | Lakehouse / Delta ou Iceberg selon architecture | Iceberg étudié, non installé | Nécessite un catalogue et un moteur compatibles |
| Catalogue | Métadonnées de plateforme / catalogue associé | Métadonnées de projet ; Nessie ou Hive Metastore possibles | Pas de catalogue transactionnel centralisé actuellement |
| Développement | Synapse Studio | JupyterLab / scripts Python | L'expérience intégrée cloud n'est pas reproduite localement |

## Rôle des services Azure
- **Abonnement Azure** : périmètre de facturation et de gouvernance.
- **Groupe de ressources** : regroupe les ressources liées à l'environnement/projet.
- **Compte de stockage** : héberge le service de stockage ; l'option namespace hiérarchique permet ADLS Gen2.
- **Conteneur** : point d'entrée logique pour les données.
- **Azure Data Factory (ADF)** : intégration, déplacement et orchestration des flux.
- **Azure Synapse Analytics** : environnement d'analyse combinant plusieurs capacités.
- **Synapse Studio** : interface de travail et d'administration de l'espace Synapse.
- **Spark Pool** : ressources Spark provisionnées pour exécuter des traitements distribués.
- **Synapse SQL serverless** : requêtes SQL à la demande sur des fichiers, sans pool dédié permanent.
- **Synapse SQL dedicated** : capacité SQL provisionnée pour un entrepôt de données dédié ; ce n'est pas nécessaire pour le socle du TP.

Un service intégré comme Synapse couvre plusieurs responsabilités ; dans un parcours open source, plusieurs composants séparés peuvent être nécessaires. Le tableau décrit des équivalences fonctionnelles, pas une identité technique parfaite.
