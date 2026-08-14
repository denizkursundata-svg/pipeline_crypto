# 🚀 Pipeline Crypto

Projet d'**extraction, de transformation et de stockage automatique des prix des cryptomonnaies** Bitcoin et Ethereum.

Les données sont récupérées depuis l'API **CoinGecko**, puis enregistrées dans une base de données **SQL Server** afin de pouvoir être exploitées pour de l'analyse et de la visualisation, notamment avec **Power BI**.

## 📌 Architecture du projet

```text
CoinGecko API
      ↓
   extract.py
      ↓
Extraction des prix
Bitcoin / Ethereum
      ↓
   SQL Server
      ↓
    Power BI
```

## 🛠️ Technologies utilisées

* 🐍 **Python**
* 🌐 **API CoinGecko**
* 🗄️ **SQL Server**
* 🔌 **PyODBC**
* 📊 **Power BI**
* 🔧 **Git / GitHub**

## 📁 Structure du projet

```text
pipeline_crypto/
│
├── extract.py
├── donne_crypto.json
├── readme.md
└── .gitignore
```

### `extract.py`

Le script principal de la pipeline.

Il réalise les étapes suivantes :

1. Interroge l'API CoinGecko.
2. Récupère les prix du **Bitcoin** et de l'**Ethereum** en USD.
3. Enregistre la date et l'heure de l'extraction.
4. Se connecte à SQL Server avec `pyodbc`.
5. Insère les données dans la table `prix_crypto`.
6. Affiche un message indiquant si l'extraction et l'insertion ont réussi.

### `donne_crypto.json`

Fichier JSON utilisé pour stocker les données liées aux cryptomonnaies.

## 🗄️ Base de données

Les données extraites sont enregistrées dans une base **SQL Server**.

La table utilisée est :

```sql
prix_crypto
```

avec notamment les informations suivantes :

| Colonne           | Description                   |
| ----------------- | ----------------------------- |
| `date_extraction` | Date et heure de l'extraction |
| `prix_bitcoin`    | Prix du Bitcoin en USD        |
| `prix_ethereum`   | Prix de l'Ethereum en USD     |

## 🔄 Fonctionnement de la pipeline

### 1. Extraction

Le script utilise l'API CoinGecko pour récupérer les prix actuels :

```text
Bitcoin → USD
Ethereum → USD
```

### 2. Transformation

Les données récupérées sont associées à la date et à l'heure de l'extraction afin de conserver un historique.

### 3. Chargement

Les données sont ensuite insérées dans SQL Server grâce à `pyodbc`.

Exemple de requête utilisée :

```sql
INSERT INTO prix_crypto
(date_extraction, prix_bitcoin, prix_ethereum)
VALUES (?, ?, ?)
```

## ⚙️ Installation

### Prérequis

Installer :

* Python 3
* SQL Server
* ODBC Driver 17 for SQL Server
* Git

Puis installer la librairie Python nécessaire :

```bash
pip install pyodbc
```

Les modules `urllib`, `json` et `datetime` utilisés par le projet font partie de la bibliothèque standard Python.

## ▶️ Exécution

Depuis le dossier du projet :

```bash
python extract.py
```

Si l'appel à l'API fonctionne, le script affiche un message de réussite.

L'insertion dans SQL Server est ensuite effectuée automatiquement.

## 🔐 Configuration SQL Server

La connexion utilise une authentification Windows avec une configuration de type :

```text
DRIVER={ODBC Driver 17 for SQL Server}
SERVER=<VOTRE_SERVEUR>
DATABASE=CryptoDB
Trusted_Connection=yes
```

⚠️ Les informations spécifiques à votre environnement SQL Server ne doivent pas être publiées dans un dépôt public.

Il est recommandé d'utiliser des variables d'environnement ou un fichier de configuration ignoré par Git pour les informations sensibles.

## 📊 Utilisation avec Power BI

Une fois les données présentes dans SQL Server, elles peuvent être connectées à **Power BI** afin de créer :

* 📈 évolution du prix du Bitcoin
* 📈 évolution du prix de l'Ethereum
* 📊 comparaison Bitcoin / Ethereum
* 🕐 évolution des prix dans le temps
* 📌 indicateurs et tableaux de bord

## 🎯 Objectif du projet

Ce projet permet de mettre en pratique une pipeline de données complète :

**API → Python → SQL Server → Power BI**

Il constitue un exemple de projet orienté **Data Engineering / Data Analytics**, avec extraction de données, stockage SQL et visualisation.

## 🚀 Améliorations possibles

Quelques évolutions prévues ou possibles :

* [ ] Automatiser l'exécution du script
* [ ] Ajouter d'autres cryptomonnaies
* [ ] Ajouter une gestion plus avancée des erreurs API
* [ ] Utiliser des variables d'environnement pour la connexion SQL
* [ ] Ajouter des logs
* [ ] Créer un dashboard Power BI
* [ ] Ajouter des indicateurs de performance
* [ ] Conteneuriser la pipeline avec Docker

---

**Projet Pipeline Crypto 🚀**
*API → Python → SQL Server → Power BI*

