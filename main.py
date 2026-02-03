import requests
import time

TOKEN = "7663503162:AAGeJx7j4А2zFw2AbYgHThIpoKokeZjv3W0"
CHAT_ID = "513835672"

URL = "https://www.vinted.fr/catalog?search_text=mario%20party%20jamboree&price_to=38&currency=EUR&page=1&time=1770141305"

seen = set()

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})

while True:
    r = requests.get(URL)
    
    if r.status_code == 200:
        data = r.text
        
        if data not in seen:
            send_telegram("Nouvelle annonce Vinted détectée 🔥")
            seen.add(data)

    time.sleep(120)
