

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
import pyotp
import time
import re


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


 # laisser la page se charger
time.sleep(2)

####################### Connection réussie, on peut maintenant récupérer les notes #######################

grid = driver.find_element(By.CSS_SELECTOR, "vaadin-grid")
last_height = 0

while True:
    driver.execute_script("""
        let grid = arguments[0];
        grid.scrollTop = grid.scrollHeight;
    """, grid)

    time.sleep(1)

    new_height = driver.execute_script("return arguments[0].scrollHeight", grid)

    if new_height == last_height:
        break

    last_height = new_height


# récupérer les cellules après le scroll complet
cells = driver.find_elements(By.CSS_SELECTOR, "vaadin-grid-cell-content")

notes = {}
last_label = None

for c in cells:
    text = c.text.strip()
    if not text:
        continue

    match = re.search(r'\d+(?:\.\d+)?/20', text)

    if match:
        if last_label:
            notes[last_label] = match.group()
    else:
        if text not in ["Aucun résultat", "VAL", "NON-VAL"]:
            last_label = text

print("Notes récupérées :")
print(notes)
time.sleep(10)
data = driver.execute_script("""
let grid = document.querySelector('vaadin-grid');

if (!grid || !grid._cache || !grid._cache.pages) return [];

let items = [];

// parcourir toutes les pages si elles existent
for (let pageKey in grid._cache.pages) {
    let page = grid._cache.pages[pageKey];
    if (page && page.items) {
        items = items.concat(page.items);
    }
}

return items;
""")

print(data)


notes = {}
for row in data:
    for value in row.values():
        if isinstance(value, str):
            match = re.search(r'\d+(?:\.\d+)?/20', value)
            if match:
                note = match.group()
                label = value.replace(note, "").replace("VAL","").strip()
                if label:
                    notes[label] = note

print("Notes récupérées :")
print(notes)

print(data)