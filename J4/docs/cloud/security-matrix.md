# J4-09 — Matrice des rôles et permissions

Principe directeur : moindre privilège, séparation des responsabilités et accès accordé uniquement au besoin.

| Profil | Bronze | Silver | Gold | Responsabilités |
|---|---|---|---|---|
| Équipe ingestion | Écriture contrôlée | Lecture limitée | Aucun accès par défaut | Déposer les sources et métadonnées |
| Data Engineering | Lecture/écriture | Lecture/écriture | Écriture contrôlée | Qualifier, transformer, contrôler et publier |
| Analyste métier | Aucun accès par défaut | Lecture selon besoin | Lecture | Consommer les jeux validés |
| Administrateur plateforme | Gestion selon habilitation | Gestion selon habilitation | Gestion selon habilitation | Identités, configuration, audit et incidents |

## Concepts Azure à distinguer
- **Microsoft Entra ID** : identité des utilisateurs, groupes et identités applicatives ; authentification.
- **Azure RBAC** : autorisations attribuées à un principal sur un périmètre Azure (abonnement, groupe de ressources, compte de stockage ou ressource).
- **ACL ADLS Gen2** : permissions plus fines sur les répertoires et fichiers, utiles pour contrôler l'accès aux chemins.
- **Secrets** : mots de passe, clés et jetons ; ils ne doivent pas être inscrits dans le code ou le dépôt. Un coffre de secrets comme Azure Key Vault peut être étudié pour leur gestion.
- **Journalisation** : conserver les journaux d'accès et d'administration selon la politique de l'organisation.

RBAC et ACL sont complémentaires : RBAC gère l'accès à la ressource Azure, tandis que les ACL permettent de préciser les droits sur les chemins du Data Lake. Les autorisations effectives doivent être vérifiées en tenant compte de l'héritage et des règles Azure.

## Sécurité du parcours local
- Utiliser des comptes système nominatifs et des permissions de fichiers minimales.
- Séparer les répertoires de développement, de test et de production.
- Ne jamais committer `.env`, clés, mots de passe ou jetons.
- Limiter les droits d'écriture sur les dossiers Bronze/Silver/Gold selon le rôle.
- Sauvegarder les fichiers de configuration sans secrets et documenter les versions des outils.
- Si MinIO est ajouté, activer l'authentification, définir des politiques par bucket et protéger les identifiants.
