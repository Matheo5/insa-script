from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pyotp
import time

# --- Config utilisateur ---
URL_LOGIN = "https://mdw.insa-rennes.fr/inscriptions"
USERNAME = "mraimbau"
PASSWORD = "Put1vr@imentla?"
SECRET_2FA = "Z5LRVXN3XNPEASGP3FUG2ACLSTSINXET"  # secret TOTP

# --- Générer le code 2FA ---
totp = pyotp.TOTP(SECRET_2FA)
code_2fa = totp.now()

# --- Lancer Safari ---
driver = webdriver.Safari()
driver.get(URL_LOGIN)
time.sleep(2)

# --- Remplir login/mot de passe ---
driver.find_element(By.NAME, "username").send_keys(USERNAME)
driver.find_element(By.NAME, "password").send_keys(PASSWORD + Keys.RETURN)

# --- Attendre que la page 2FA charge ---
time.sleep(3)

# --- Remplir le code 2FA ---
input_2fa = driver.find_element(By.ID, "token")
input_2fa.send_keys(code_2fa)
input_2fa.send_keys(Keys.RETURN)

time.sleep(5)  # attendre que Pegaz charge après le 2FA

print("Connecté ! URL actuelle :", driver.current_url)
driver.quit()