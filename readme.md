# 🚀 Pipeline Crypto

Projet de **pipeline ETL en Python** permettant de récupérer automatiquement les prix du Bitcoin et de l'Ethereum depuis l'API CoinGecko, puis de les enregistrer dans une base de données SQL Server.

L'objectif est de construire une chaîne de traitement simple et automatisée :

**API → Python → SQL Server → Power BI**

---

## 📌 Présentation du projet

Cette pipeline permet de :

1. 🌐 Interroger l'API CoinGecko
2. 📥 Extraire les prix du Bitcoin et de l'Ethereum
3. 🕐 Ajouter la date et l'heure de l'extraction
4. 🗄️ Insérer les données dans SQL Server
5. 📊 Préparer les données pour une analyse avec Power BI

---

## 🏗️ Architecture de la pipeline

```text
              CoinGecko API
                    │
                    ▼
          ┌──────────────────┐
          │ extraire_donnees │
          └────────┬─────────┘
                   │
                   │ Bitcoin
                   │ Ethereum
                   │ Date extraction
                   ▼
          ┌──────────────────┐
          │ inserer_donnees  │
          └────────┬─────────┘
                   │
                   ▼
             SQL Server
                   │
                   ▼
              Power BI
```

---

## 🛠️ Technologies utilisées

* 🐍 **Python**
* 🌐 **CoinGecko API**
* 🗄️ **Microsoft SQL Server**
* 🔌 **PyODBC**
* 📊 **Power BI**
* 🔧 **Git / GitHub**

---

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

Le fichier principal de la pipeline.

Le code est organisé en trois parties :

### 1. Fonction d'extraction

La fonction `extraire_donnees()` interroge l'API CoinGecko afin de récupérer les prix actuels :

* Bitcoin → USD
* Ethereum → USD

La date et l'heure de l'extraction sont également récupérées avec `datetime.now()`.

La fonction retourne ensuite les données nécessaires à l'étape suivante.

### 2. Fonction d'insertion

La fonction `inserer_donnees()` reçoit les données extraites et établit une connexion avec SQL Server grâce à `pyodbc`.

Les données sont ensuite insérées dans la table :

```sql
dbo.prix_crypto
```

avec la requête :

```sql
INSERT INTO dbo.prix_crypto
(prix_bitcoin, prix_ethereum, date_extraction)
VALUES (?, ?, ?)
```

L'utilisation de paramètres `?` permet d'envoyer les valeurs séparément de la requête SQL.

### 3. Fonction principale

La fonction `main()` orchestre les différentes étapes :

```text
extraire_donnees()
       ↓
Vérification des données
       ↓
inserer_donnees()
```

Si l'extraction échoue et retourne `None`, l'insertion SQL n'est pas exécutée.

---

## 🔄 Fonctionnement

### Étape 1 — Extraction

Python envoie une requête à l'API CoinGecko.

```text
CoinGecko
    ↓
Bitcoin USD
Ethereum USD
```

### Étape 2 — Préparation

Les prix récupérés sont associés à la date et à l'heure de l'extraction.

```text
prix Bitcoin
prix Ethereum
date extraction
```

### Étape 3 — Chargement

Les données sont envoyées vers SQL Server avec `pyodbc`.

```text
Python
  ↓
PyODBC
  ↓
SQL Server
  ↓
dbo.prix_crypto
```

---

## 🗄️ Base de données SQL Server

La table utilisée par la pipeline est :

```text
dbo.prix_crypto
```

Elle contient notamment :

| Colonne           | Description                   |
| ----------------- | ----------------------------- |
| `prix_bitcoin`    | Prix du Bitcoin en USD        |
| `prix_ethereum`   | Prix de l'Ethereum en USD     |
| `date_extraction` | Date et heure de l'extraction |

---

## ⚙️ Configuration

La connexion SQL Server utilise :

```text
ODBC Driver 17 for SQL Server
```

ainsi qu'une authentification Windows :

```text
Trusted_Connection=yes
```

Exemple de configuration :

```text
DRIVER={ODBC Driver 17 for SQL Server}
SERVER=<VOTRE_SERVEUR>
DATABASE=CryptoDB
Trusted_Connection=yes
```

⚠️ Les informations propres à votre environnement ne doivent pas être exposées dans un dépôt public.

Pour un projet destiné à être partagé, il est préférable d'utiliser des variables d'environnement pour les paramètres de connexion.

---

## 📦 Installation

### Prérequis

* Python 3
* SQL Server
* ODBC Driver 17 for SQL Server
* Git

Installer la librairie nécessaire :

```bash
pip install pyodbc
```

Les modules `urllib.request`, `json` et `datetime` utilisés par Python sont disponibles dans la bibliothèque standard.

---

## ▶️ Exécution

Depuis le dossier du projet :

```bash
python extract.py
```

Le programme :

1. appelle l'API CoinGecko ;
2. récupère les prix ;
3. affiche le résultat de l'extraction ;
4. se connecte à SQL Server ;
5. insère les données dans `dbo.prix_crypto` ;
6. confirme la réussite de l'insertion.

En cas d'erreur, un message est affiché afin d'identifier l'étape qui a échoué.

---

## 📊 Utilisation avec Power BI

Les données stockées dans SQL Server peuvent ensuite être utilisées dans **Power BI** pour construire un tableau de bord.

Exemples de visualisations :

* 📈 évolution du prix du Bitcoin
* 📈 évolution du prix de l'Ethereum
* 📊 comparaison Bitcoin / Ethereum
* 🕐 évolution des prix dans le temps
* 📌 indicateurs et KPI

---

## 🎯 Objectif du projet

Ce projet me permet de mettre en pratique les différentes étapes d'une pipeline de données :

**Extraction → Transformation → Chargement (ETL)**

Il combine :

**API → Python → SQL Server → Power BI**

Ce projet constitue une première mise en pratique orientée **Data Engineering et Data Analytics**.

---

## 🚀 Améliorations possibles

* [ ] Automatiser l'exécution de la pipeline
* [ ] Ajouter d'autres cryptomonnaies
* [ ] Ajouter des logs
* [ ] Améliorer la gestion des erreurs API
* [ ] Utiliser des variables d'environnement
* [ ] Ajouter des tests unitaires
* [ ] Créer un dashboard Power BI
* [ ] Ajouter des indicateurs de performance
* [ ] Conteneuriser le projet avec Docker

---

## 👨‍💻 Projet

**Pipeline Crypto 🚀**

Une pipeline de données permettant de récupérer des données réelles depuis une API, de les traiter avec Python et de les stocker dans SQL Server pour leur analyse avec Power BI.
