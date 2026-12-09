# Pipeline Crypto — exercice ETL Python

Mini-projet d'apprentissage qui interroge l'API CoinGecko pour récupérer les prix du Bitcoin et de l'Ethereum en USD, puis tente de les insérer dans SQL Server.

**Statut : exercice d'apprentissage.** Le dépôt illustre une extraction API et un chargement SQL simples. Il ne contient pas de tests automatisés, d'orchestration planifiée ni de rapport Power BI livré.

## Flux

```text
CoinGecko API -> Python -> SQL Server
```

## Technologies

- Python 3.10+
- CoinGecko API
- pyodbc
- Microsoft SQL Server
- ODBC Driver 18 for SQL Server (ou un pilote compatible configuré)

## Prérequis

- Python installé
- Une instance SQL Server accessible
- Le pilote ODBC SQL Server installé
- Une base `CryptoDB` et une table `dbo.prix_crypto` créées

Schéma minimal attendu :

```sql
CREATE TABLE dbo.prix_crypto (
    id BIGINT IDENTITY(1,1) PRIMARY KEY,
    prix_bitcoin DECIMAL(20, 8) NOT NULL,
    prix_ethereum DECIMAL(20, 8) NOT NULL,
    date_extraction DATETIMEOFFSET NOT NULL
);
```

## Installation

```bash
python -m venv .venv
```

Windows :

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux :

```bash
source .venv/bin/activate
```

Installer la dépendance :

```bash
python -m pip install -r requirements.txt
```

## Configuration

Définir les variables d'environnement avant le lancement.

PowerShell avec authentification Windows :

```powershell
$env:SQL_SERVER="NOM_DE_VOTRE_SERVEUR"
$env:SQL_DATABASE="CryptoDB"
$env:SQL_DRIVER="ODBC Driver 18 for SQL Server"
$env:SQL_TRUSTED_CONNECTION="yes"
```

Pour une authentification SQL, définir `SQL_TRUSTED_CONNECTION=no`, `SQL_USERNAME` et `SQL_PASSWORD`. Ne jamais inscrire de mot de passe dans le code ou le dépôt.

## Exécution

```bash
python extract.py
```

Le script applique un timeout à la requête HTTP, valide la présence de prix numériques et journalise les erreurs. Si l'extraction échoue, l'insertion n'est pas tentée.

## Fichiers

- `extract.py` : extraction CoinGecko, configuration de connexion et insertion SQL.
- `donne_crypto.json` : fichier de données historique conservé dans le dépôt ; il n'est pas consommé par le script actuel.
- `requirements.txt` : dépendances Python.

## Limites connues

- Le script ne crée pas la base ni la table SQL Server.
- Le projet n'a pas encore de tests automatisés.
- L'exécution est manuelle ; aucune planification n'est configurée.
- Le fichier JSON historique n'est pas intégré au flux d'exécution.
- Le dashboard Power BI est une piste d'exploitation, pas un livrable inclus.

Ce dépôt est conservé comme exercice d'apprentissage et ne doit pas être interprété comme un pipeline de production.
