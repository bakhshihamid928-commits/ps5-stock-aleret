import os
import re
import requests
import sys
import unicodedata

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

URL = "https://www.playstation.com/fr-fr/ps5/digital-edition-825-gb/product/PSD001-PSDE01916_79-PS5DIGITALKKBAEE/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
}

try:
    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()
    page = response.text

    text = re.sub(r"<[^>]+>", " ", page)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"\s+", " ", text).lower()

    unavailable = [
        "actuellement en rupture de stock",
        "non disponible a l'achat",
        "indisponible",
        "rupture de stock"
    ]

    available = [
        "ajouter au panier",
        "acheter maintenant"
    ]

    if any(word in text for word in unavailable):
        print("PS5 is out of stock.")
        sys.exit(0)

    if not any(word in text for word in available):
        print("Stock not confirmed. No alert sent.")
        sys.exit(0)

    message = (
        "🎮 PS5 SLIM DIGITAL : STOCK POTENTIELLEMENT DISPONIBLE !\n\n"
        "Vérifie immédiatement le site officiel :\n"
        + URL
    )

    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": message},
        timeout=20
    ).raise_for_status()

    print("Telegram alert sent.")

except Exception as error:
    print("Error:", error)
    raise
