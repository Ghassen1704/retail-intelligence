# J4-08 — Organisation ADLS Gen2 et Hierarchical Namespace

## Rôle d'ADLS Gen2
Azure Data Lake Storage Gen2 est la couche de stockage du lac de données. Il conserve les fichiers et permet de structurer les données par zones et domaines. Il ne remplace ni le moteur de transformation (Spark/Synapse), ni l'orchestrateur (ADF).

## Organisation proposée
Compte de stockage : `st<env><projet><region>` (nom réel à définir selon les règles Azure).  
Conteneur : `retail-data`.

```text
retail-data/
├── bronze/
│   └── tpcxbb/<source>/<date_ingestion>/
├── silver/
│   └── retail/<jeu>/<version_ou_date_traitement>/
├── gold/
│   └── retail/<domaine>/<jeu>/annee=YYYY/
├── quarantine/
│   └── <jeu>/<date_ingestion>/
└── metadata/
    ├── schemas/
    ├── quality/
    └── lineage/
```

| Zone | Contenu | Opérations | Accès recommandé |
|---|---|---|---|
| Bronze | Données sources brutes, conservées au plus proche de l'entrée | Ajout contrôlé, immutabilité logique | Ingestion et Data Engineering |
| Silver | Données nettoyées, typées, dédoublonnées et contrôlées | Écriture par pipeline, lecture analytique autorisée | Data Engineering |
| Gold | Agrégats et jeux orientés indicateurs métier | Publication versionnée | Analystes et consommateurs métier en lecture |
| Quarantine | Enregistrements rejetés ou non conformes | Accès restreint, diagnostic | Data Engineering / administrateurs |
| Metadata | Schémas, rapports qualité, provenance et lignage | Mise à jour contrôlée | Data Engineering / gouvernance |

## Conventions et traçabilité
- Noms en minuscules, sans espaces, séparés par `_` ou `/`.
- Inclure la source, le jeu et la date/version de traitement dans les chemins.
- Partitionner uniquement selon les dimensions utiles aux lectures, par exemple `annee=YYYY`.
- Conserver un identifiant de lot, la date d'ingestion, la version du schéma et le statut qualité dans les métadonnées lorsque le pipeline le permet.
- Ne pas écraser silencieusement les données brutes ; conserver une stratégie de rétention validée par le responsable du projet.
- La durée de rétention doit être fixée selon les contraintes métier, légales, de coût et de conservation ; aucune durée arbitraire n'est imposée ici.

## Hierarchical Namespace (HNS)
Le HNS active une organisation hiérarchique réelle des répertoires et fichiers dans le compte de stockage. Il permet notamment des opérations de gestion de répertoires et fichiers adaptées aux workloads analytiques et à l'écosystème Hadoop. Il facilite l'utilisation de chemins et de permissions de type ACL au niveau des répertoires et fichiers. Il ne constitue pas à lui seul un moteur analytique ni un système complet de gouvernance.

## Formats
- **Parquet** : format de fichier colonnaire efficace pour les analyses, avec schéma et compression ; il est utilisé dans le projet local.
- **Apache Iceberg** : format de table lakehouse qui ajoute une couche de métadonnées et des mécanismes de gestion de table (snapshots, évolution du schéma, transactions selon moteur/catalogue). Il n'est pas installé dans le parcours local actuel.
