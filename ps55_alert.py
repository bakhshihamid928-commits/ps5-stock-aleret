
import os
import urllib.parse
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

PRODUCT_URL = "https://www.playstation.com/fr-fr/ps5/digital-edition-825-gb/product/PSD001-PSDE01916_79-PS5DIGITALKKBAEE/"

req = urllib.request.Request(
    PRODUCT_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(req, timeout=30) as response:
    page = response.read().decode("utf-8", errors="ignore")

if "Actuellement en rupture de stock" in page or "Non disponible à l'achat" in page:
    print("PS5 is currently out of stock.")
    raise SystemExit(0)

if "PlayStation" not in page or "PS5" not in page:
    raise RuntimeError("Could not verify the product page.")

message = (
    "⚠️ Possible PS5 STOCK UPDATE!\n"
    "Check the official PlayStation France page now:\n"
    + PRODUCT_URL
)

api_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": CHAT_ID,
    "text": message
}).encode()

request = urllib.request.Request(api_url, data=data)

with urllib.request.urlopen(request, timeout=20) as response:
    print(response.read().decode())

print("Stock check completed.")
