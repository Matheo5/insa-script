from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pyotp
import re
import json
import os


# ---------------- Configuration utilisateur ----------------
URL_LOGIN = "https://mdw.insa-rennes.fr/inscriptions"        # Remplace par l'URL de connexion
USERNAME = "mraimbau"
PASSWORD = "Jeuxsuisc0n!"
SECRET_2FA = "Z5LRVXN3XNPEASGP3FUG2ACLSTSINXET"       # TOTP 2FA
NOTES_FILE = "notes.json"              # fichier pour stocker les notes précédentes
# -----------------------------------------------------------


def generate_2fa_code(secret):
    totp = pyotp.TOTP(secret)
    return totp.now()


def get_notes(cells):

    texts = [c.text.strip() for c in cells if c.text.strip()]
    notes = {}

    for i, t in enumerate(texts):

        match = re.search(r'\d+(?:\.\d+)?/20', t)

        if match and i > 0:

            label = texts[i-1]
            note = match.group()

            if label not in ["VAL", "NON-VAL", "Aucun résultat"]:
                notes[label] = note

    return notes


# ---------------- Lancement navigateur ----------------

driver = webdriver.Safari()
wait = WebDriverWait(driver, 15)

driver.get(URL_LOGIN)


# ---------------- Login ----------------

wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)

driver.find_element(By.NAME, "password").send_keys(PASSWORD + Keys.RETURN)


# ---------------- 2FA ----------------

code_2fa = generate_2fa_code(SECRET_2FA)

input_2fa = wait.until(
    EC.presence_of_element_located((By.ID, "token"))
)

input_2fa.send_keys(code_2fa)
input_2fa.send_keys(Keys.RETURN)


# ---------------- Aller aux notes ----------------

print("Connexion réussie")

bouton_notes = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//vaadin-button[contains(., 'Notes et résultats')]"))
)

bouton_notes.click()


# ---------------- Scroll du tableau ----------------

grid = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "vaadin-grid"))
)

last_scroll = -1

while True:

    driver.execute_script("""
    let grid = arguments[0];
    let table = grid.shadowRoot.querySelector('#table');
    if (table) table.scrollTop = table.scrollHeight;
    """, grid)

    time.sleep(0.5)

    new_scroll = driver.execute_script("""
    let grid = arguments[0];
    let table = grid.shadowRoot.querySelector('#table');
    return table ? table.scrollTop : 0;
    """, grid)

    if new_scroll == last_scroll:
        break

    last_scroll = new_scroll


# ---------------- Récupération cellules ----------------

cells = driver.find_elements(By.CSS_SELECTOR, "vaadin-grid-cell-content")

print("Nombre de cellules trouvées :", len(cells))


# ---------------- Extraction des notes ----------------

notes = get_notes(cells)

print("Notes récupérées :")
print(notes)


# ---------------- Charger anciennes notes ----------------

if os.path.exists(NOTES_FILE):

    with open(NOTES_FILE, "r") as f:
        old_notes = json.load(f)

else:
    old_notes = {}


# ---------------- Comparer ----------------

nouvelles_notes = {
    k: v for k, v in notes.items()
    if k not in old_notes or old_notes[k] != v
}

if nouvelles_notes:

    print("Nouvelles notes détectées :")
    print(nouvelles_notes)

else:

    print("Aucune nouvelle note.")


# ---------------- Sauvegarde ----------------

with open(NOTES_FILE, "w") as f:
    json.dump(notes, f, indent=2)

print("Notes enregistrées dans", NOTES_FILE)


driver.quit()