
import os
import re
import sys
import unicodedata
import requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

URL = "https://www.playstation.com/fr-fr/ps5/digital-edition-825-gb/product/PSD001-PSDE01916_79-PS5DIGITALKKBAEE/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()

    page = response.text

    text = re.sub(r"<[^>]+>", " ", page)
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        c for c in text
        if not unicodedata.combining(c)
    )
    text = re.sub(r"\s+", " ", text).lower()

    unavailable = [
        "actuellement en rupture de stock",
        "non disponible a l'achat"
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
        "🎮 PS5 SLIM DIGITAL : STOCK POTENTIEL !\n\n"
        "Vérifie immédiatement le site officiel :\n"
        + URL
    )

    result = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": message
        },
        timeout=20
    )

    result.raise_for_status()

    print("Telegram alert sent.")

except Exception as error:
    print("Error:", error)
    raise
