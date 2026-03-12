import requests
from bs4 import BeautifulSoup
import json
from plyer import notification

URL_LOGIN = "https://pegaz.exemple.com/login"
URL_NOTES = "https://pegaz.exemple.com/notes"
https://mdw.insa-rennes.fr/inscriptions?continue

USERNAME = "ton_identifiant"
PASSWORD = "ton_mot_de_passe"


session = requests.Session()

# connexion
payload = {
    "username": USERNAME,
    "password": PASSWORD
}

session.post(URL_LOGIN, data=payload)

# récupérer les notes
response = session.get(URL_NOTES)
soup = BeautifulSoup(response.text, "html.parser")

notes = []

for note in soup.select(".note"):
    matiere = note.select_one(".matiere").text
    valeur = note.select_one(".valeur").text
    notes.append(f"{matiere}:{valeur}")


# charger anciennes notes
try:
    with open("notes.json", "r") as f:
        anciennes_notes = json.load(f)
except:
    anciennes_notes = []

# comparer
nouvelles = [n for n in notes if n not in anciennes_notes]

if nouvelles:
    notification.notify(
        title="Nouvelle note !",
        message="\n".join(nouvelles),
        timeout=10
    )

# sauvegarder
with open("notes.json", "w") as f:
    json.dump(notes, f)