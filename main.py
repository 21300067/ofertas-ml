from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import requests
import time

# ===== CONFIG =====
TELEGRAM_TOKEN = "7734895388:AAEm49j5NMDE1gfUJJCyCsLQvmETcrfHmJU"
CHAT_ID = "1506195165"

# ===== TELEGRAM =====
def enviar_telegram(mensaje):
    url = f"https://api.telegram.org/bot7734895388:AAEm49j5NMDE1gfUJJCyCsLQvmETcrfHmJU/sendMessage"
    try:
        requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": mensaje
        })
    except Exception as e:
        print("Error enviando mensaje:", e)

# ===== SELENIUM CONFIG =====
options = webdriver.ChromeOptions()

# 🔥 MODO STEALTH (anti-detección)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# ocultar selenium
driver.execute_script(
    "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
)

# ===== URL (más estable que ofertas dinámicas)
driver.get("https://listado.mercadolibre.com.mx/celulares")

wait = WebDriverWait(driver, 15)

# 🔥 esperar cualquier link (más robusto)
links = wait.until(
    EC.presence_of_all_elements_located((By.TAG_NAME, "a"))
)

print("Links encontrados:", len(links))

contador = 0

for link in links:
    try:
        href = link.get_attribute("href")
        texto = link.text.strip()

        # 🔥 detectar posibles productos
        if href and ("MLM" in href or "/p/" in href):
            if len(texto) > 20:
                mensaje = f"🔥 POSIBLE OFERTA\n\n{texto[:100]}\n🔗 {href}"
                enviar_telegram(mensaje)

                print("Enviado:", texto[:50])

                contador += 1
                time.sleep(1)

                if contador >= 3:
                    break

    except:
        continue

driver.quit()

print("Proceso terminado")