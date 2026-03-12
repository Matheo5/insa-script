import requests

LOGIN_URL = "https://mdw.insa-rennes.fr/inscriptions"

username = "mraimbau"
password = "Put1vr@imentla?"

session = requests.Session()

payload = {
    "username": username,
    "password": password
}

response = session.post(LOGIN_URL, data=payload)

print("Status code :", response.status_code)
print(response.text[:500])