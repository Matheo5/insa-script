

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import os
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from collections import OrderedDict

import subprocess
import time
import pyotp
import time
import re
import json
import os
from plyer import notification
import requests

load_dotenv("../keys.env")

# ---------------- Configuration utilisateur ----------------
URL_LOGIN = os.getenv("URL_LOGIN")       # Remplace par l'URL de connexion
print(URL_LOGIN)
USERNAME = os.getenv("INSA_USERNAME")
print(USERNAME)
PASSWORD = os.getenv("INSA_PASSWORD")
print(PASSWORD)
SECRET_2FA = os.getenv("INSA_TOTP_SECRET")  # TOTP 2FA
WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK") # URL du webhook Discord
NOTES_FILE = "../notes.json"              # fichier pour stocker les notes précédentes
# -----------------------------------------------------------

# --------------------- Fonction pour envoyer une notification discord ---------------------
def notify_discord(message):
    webhook = os.getenv("DISCORD_WEBHOOK")

    data = {
        "content": message
    }

    requests.post(WEBHOOK_URL, json=data)


# --------------------- Fonction pour générer le code 2FA ---------------------
def generate_2fa_code(secret):
    totp = pyotp.TOTP(secret)
    return totp.now()

# --------------------- Récupération des notes ---------------------
def get_notes(cells):

    texts = [c.text.strip() for c in cells if c.text.strip()]
    
    notes = {}

    for i, t in enumerate(texts):

        match = re.search(r'\d+(?:\.\d+)?/20', t)

        if match and i > 0:
            label = texts[i-1]
            note = match.group()

            if label not in ["VAL", "NON-VAL"]:
                notes[label] = note

    return notes


def compare_notes(old_notes, new_notes):

    nouvelles = {}
    modifiees = {}

    for matiere, note in new_notes.items():

        if matiere not in old_notes:
            nouvelles[matiere] = note

        elif old_notes[matiere] != note:
            modifiees[matiere] = (old_notes[matiere], note)

    return nouvelles, modifiees


# --- Start browser ---
options = Options()

options.add_argument("--headless")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service("/usr/bin/chromedriver")

driver = webdriver.Chrome(service=service, options=options)
driver.get(URL_LOGIN)
time.sleep(2)

# --- Login ---
driver.find_element(By.NAME, "username").send_keys(USERNAME)
driver.find_element(By.NAME, "password").send_keys(PASSWORD + Keys.RETURN)
time.sleep(1)

# --- 2FA ---
code_2fa = generate_2fa_code(SECRET_2FA)
input_2fa = driver.find_element(By.ID, "token")
input_2fa.send_keys(code_2fa)
input_2fa.send_keys(Keys.RETURN)
time.sleep(1)

# --- Récupération des notes ---
# Après connexion et chargement de la page des notes
time.sleep(1)  # laisser la page se charger
wait = WebDriverWait(driver, 10)

print("Tentative de récupération des notes...")
# --- Cliquer sur le bouton "Notes et résultats" ---
bouton_notes = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//vaadin-button[contains(., 'Notes et résultats')]"))
)
bouton_notes.click()


 # laisser la page se charger
time.sleep(2)

####################### Connection réussie, on peut maintenant récupérer les notes #######################

# --- Scroll complet du grid pour charger toutes les lignes ---
grid = driver.find_element(By.CSS_SELECTOR, "vaadin-grid")
# récupérer les cellules 
cells = driver.find_elements(By.CSS_SELECTOR, "vaadin-grid-cell-content")
notes = OrderedDict()
scroll_position = 0
step = 300  # pixels par scroll

while True:

    driver.execute_script("""
    let grid = arguments[0];
    let table = grid.shadowRoot.querySelector('#table');
    if (table) table.scrollTop = arguments[1];
    """, grid, scroll_position)

    time.sleep(0.8)

    cells = driver.find_elements(By.CSS_SELECTOR, "vaadin-grid-cell-content")
    partial_notes = get_notes(cells)

    for k, v in partial_notes.items():
        if k not in notes:
            notes[k] = v

    # debug
    print(f"Scroll position: {scroll_position}")
    print(f"Notes trouvées: {len(notes)}")

    scroll_position += step

    max_scroll = driver.execute_script("""
    let grid = arguments[0];
    let table = grid.shadowRoot.querySelector('#table');
    return table ? table.scrollHeight : 0;
    """, grid)

    if scroll_position >= max_scroll:
        break

print("Notes récupérées :")
print(notes)

# --- Charger les anciennes notes (si le fichier existe) ---
if os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, "r") as f:
    	old_notes = json.load(f)
else:
    old_notes = {}

# --- Comparer les nouvelles notes avec les anciennes ---
nouvelles_notes = {k: v for k, v in notes.items() if k not in old_notes or old_notes[k] != v}

if nouvelles_notes:
    print("Nouvelles notes détectées :")
    print(nouvelles_notes)
    for matiere, note in nouvelles_notes.items():
        message = f"{matiere} : {note}"
        notify_discord(message)

else:
    print("Aucune nouvelle note.")

# --- Sauvegarder les notes actuelles dans le fichier ---
with open(NOTES_FILE, "w") as f:
    json.dump(notes, f, indent=2)

print(f"Notes enregistrées dans {NOTES_FILE}")
