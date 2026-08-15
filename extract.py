import urllib.request
import json
from datetime import datetime
import pyodbc

# 🌐 1. Fonction d'extraction
def extraire_donnees():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            
        prix_btc = data['bitcoin']['usd']
        prix_eth = data['ethereum']['usd']
        date_actuelle = datetime.now()
        
        print("API interrogée avec succès ! 🟢")
        return prix_btc, prix_eth, date_actuelle

    except Exception as e:
        print("Erreur lors de l'extraction API : 🔴", e)
        return None

# 🗄️ 2. Fonction d'insertion
def inserer_donnees(donnees):
    try:
        prix_btc, prix_eth, date_actuelle = donnees
        
        # Connexion à SQL Server
        conn = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=DESKTOP-0RS8ES2;'
            'DATABASE=CryptoDB;'
            'Trusted_Connection=yes;'
        )
        cursor = conn.cursor()

        # Requête d'insertion
        sql = "INSERT INTO dbo.prix_crypto (prix_bitcoin, prix_ethereum, date_extraction) VALUES (?, ?, ?)"
        cursor.execute(sql, (prix_btc, prix_eth, date_actuelle))
        
        # Validation et fermeture
        conn.commit()
        cursor.close()
        conn.close()

        print("Données insérées avec succès dans SQL Server ! 🟢")
        
    except Exception as e:
        print("Erreur lors de l'insertion SQL : 🔴", e)

# 🎼 3. Orchestration principale
def main():
    donnees = extraire_donnees()
    if donnees:
        inserer_donnees(donnees)

if __name__ == "__main__":
    main()