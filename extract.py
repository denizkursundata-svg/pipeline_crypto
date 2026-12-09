import json
import logging
import os
import urllib.request
from contextlib import closing
from datetime import datetime, timezone

import pyodbc

API_URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
REQUEST_TIMEOUT_SECONDS = 15

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def extraire_donnees():
    """Extract Bitcoin and Ethereum prices from CoinGecko."""
    request = urllib.request.Request(API_URL, headers={"User-Agent": "DE-Forge-learning-pipeline/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            data = json.loads(response.read().decode("utf-8"))

        prix_btc = data["bitcoin"]["usd"]
        prix_eth = data["ethereum"]["usd"]
        if not isinstance(prix_btc, (int, float)) or not isinstance(prix_eth, (int, float)):
            raise ValueError("L'API n'a pas retourné des prix numériques.")

        logging.info("Extraction CoinGecko réussie.")
        return prix_btc, prix_eth, datetime.now(timezone.utc)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        logging.exception("Échec de l'extraction CoinGecko : %s", exc)
        return None


def build_connection_string() -> str:
    """Build the SQL Server connection string from environment variables."""
    server = os.getenv("SQL_SERVER")
    database = os.getenv("SQL_DATABASE", "CryptoDB")
    driver = os.getenv("SQL_DRIVER", "ODBC Driver 18 for SQL Server")
    trusted = os.getenv("SQL_TRUSTED_CONNECTION", "yes").lower() in {"1", "true", "yes"}

    if not server:
        raise ValueError("La variable SQL_SERVER doit contenir le nom de votre serveur SQL Server.")

    parts = [f"DRIVER={{{driver}}}", f"SERVER={server}", f"DATABASE={database}"]
    if trusted:
        parts.append("Trusted_Connection=yes")
    else:
        username = os.getenv("SQL_USERNAME")
        password = os.getenv("SQL_PASSWORD")
        if not username or not password:
            raise ValueError("SQL_USERNAME et SQL_PASSWORD sont requis si l'authentification Windows est désactivée.")
        parts.extend([f"UID={username}", f"PWD={password}"])
    if driver.startswith("ODBC Driver 18"):
        parts.append("Encrypt=yes")
        parts.append("TrustServerCertificate=" + os.getenv("SQL_TRUST_SERVER_CERTIFICATE", "no"))
    return ";".join(parts) + ";"


def inserer_donnees(donnees) -> bool:
    """Insert one extracted snapshot into SQL Server."""
    if not donnees:
        return False

    sql = """
        INSERT INTO dbo.prix_crypto (prix_bitcoin, prix_ethereum, date_extraction)
        VALUES (?, ?, ?)
    """
    try:
        connection_string = build_connection_string()
        with closing(pyodbc.connect(connection_string, timeout=10)) as connection:
            with connection:
                cursor = connection.cursor()
                try:
                    cursor.execute(sql, donnees)
                finally:
                    cursor.close()
        logging.info("Données insérées dans dbo.prix_crypto.")
        return True
    except (pyodbc.Error, ValueError) as exc:
        logging.exception("Échec de l'insertion SQL : %s", exc)
        return False


def main() -> None:
    donnees = extraire_donnees()
    if donnees is not None:
        inserer_donnees(donnees)


if __name__ == "__main__":
    main()
