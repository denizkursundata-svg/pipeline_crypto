import urllib.request
from datetime import datetime
import json
import pyodbc

# Variable de controle
api_success = False

# 1. EXTRACT
try:
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})

    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())

    prix_btc = data['bitcoin']['usd']
    prix_eth = data['ethereum']['usd']
    date_actuelle = datetime.now()

    # Placer a la fin :s'execute si tout a fonctionner au dessus!
    api_success = True
    print("API interrogée avec succès ! 🟢")

except Exception as e:
    print("❌ Erreur lors de l'appel API :", e)    

# 2. Insertion SQL
if api_success:
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=DESKTOP-0RS8ES2;"
            "DATABASE=CryptoDB;"
            "Trusted_Connection=yes;"
        )
        cursor = conn.cursor()

        sql_query = """
        INSERT INTO prix_crypto (date_extraction, prix_bitcoin, prix_ethereum)
        VALUES (?, ?, ?)
        """

        cursor.execute(sql_query, (date_actuelle, prix_btc, prix_eth))
        conn.commit()
        cursor.close()
        conn.close()

        print("Données insérées avec succès dans SQL Server ! 🟢")

    except Exception as e:
        print("❌ Erreur lors de l'insertion SQL :", e)
else:
    print("⚠️ Insertion SQL annulée car l'API a échoué.")