import requests
import time

# --- CONFIGURATION (Mets tes infos) ---
TOKEN = "8457123595:AAHUUa7BbdqCr-gZtEWdUQl_rK-GETPNJHg"
ID = "8457123595"
SYMBOLE = "EURUSDT"

def envoyer_signal(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": ID, "text": message, "parse_mode": "Markdown"})

def obtenir_prix():
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={SYMBOLE}"
    data = requests.get(url).json()
    return float(data['price'])

print("🔥 Bot Scalping Pro avec SL/TP lancé...")

prix_depart = obtenir_prix()

while True:
    try:
        prix_actuel = obtenir_prix()
        diff = prix_actuel - prix_depart
        pips = diff * 10000 

        # Détection d'un mouvement de 1.5 Pips
        if abs(pips) >= 1.5:
            if pips > 0: # ACHAT
                tp = prix_actuel + 0.00030 # +3 pips
                sl = prix_actuel - 0.00020 # -2 pips
                msg = (f"🟢 *SIGNAL ACHAT (BUY)*\n\n"
                       f"📍 Entrée : `{round(prix_actuel, 5)}`\n"
                       f"🎯 TP : `{round(tp, 5)}`\n"
                       f"🛡️ SL : `{round(sl, 5)}`\n\n"
                       f"💰 Gain visé : 3 Pips")
            else: # VENTE
                tp = prix_actuel - 0.00030 # -3 pips
                sl = prix_actuel + 0.00020 # +2 pips
                msg = (f"🔴 *SIGNAL VENTE (SELL)*\n\n"
                       f"📍 Entrée : `{round(prix_actuel, 5)}`\n"
                       f"🎯 TP : `{round(tp, 5)}`\n"
                       f"🛡️ SL : `{round(sl, 5)}`\n\n"
                       f"💰 Gain visé : 3 Pips")
            
            envoyer_signal(msg)
            prix_depart = prix_actuel
            print("Signal envoyé avec SL/TP !")

        print(f"Prix : {round(prix_actuel, 5)} | Pips: {round(pips, 2)}")

    except Exception as e:
        print(f"Erreur : {e}")

    time.sleep(5)

