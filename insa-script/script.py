from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
import pyotp
import time
import json
from plyer import notification
import os



# ---------------- Configuration utilisateur ----------------
URL_LOGIN = "https://mdw.insa-rennes.fr/inscriptions"        # Remplace par l'URL de connexion
USERNAME = "mraimbau"
PASSWORD = "Put1vr@imentla?"
SECRET_2FA = "Z5LRVXN3XNPEASGP3FUG2ACLSTSINXET"       # TOTP 2FA
NOTES_FILE = "notes.json"              # fichier pour stocker les notes précédentes
# -----------------------------------------------------------

def generate_2fa_code(secret):
    totp = pyotp.TOTP(secret)
    return totp.now()

# --- Lancer Safari ---
driver = webdriver.Safari()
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

time.sleep(10)  # laisser la page se charger

# récupérer toutes les cellules de notes
cells = driver.find_elements(By.CSS_SELECTOR, "vaadin-grid-cell-content div")

notes = []
for cell in cells:
    text = cell.text.strip()
    if "/" in text:  # filtre les vrais scores (ex: 13.75/20)
        notes.append(text)
        print("element")

print("Notes récupérées :", notes)

driver.quit()

# --- Charger anciennes notes ---
if os.path.exists(NOTES_FILE):
    with open(NOTES_FILE, "r") as f:
        anciennes_notes = json.load(f)
else:
    anciennes_notes = []

# --- Comparer ---
nouvelles = [n for n in notes if n not in anciennes_notes]

# --- Notification si nouvelle note ---
if nouvelles:
    notification.notify(
        title="Nouvelle note Pegaz !",
        message="\n".join(nouvelles),
        timeout=10
    )

# --- Sauvegarder notes actuelles ---
with open(NOTES_FILE, "w") as f:
    json.dump(notes, f)