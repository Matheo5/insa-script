# Ce depot a pour objectif de créer un script pour notifier lors de l'ajout d'une note sur le site de relevé de note insa rennes 

(https://mdw.insa-rennes.fr/inscriptions?continue). 

lib python : 

- pyotp (2FA)
- selenium (open safari)


## Build project : 

### Création de l'environnement virtuel : 

```python
python3 -m venv .env
source .env/bin/activate
pip install -r requirements.txt
```

### Modifier le fichier keys.env

Modifier les variables d'environnement par ses identifiants, mdp, et clé 2FA (et WEBHOOOK Discord)

## Script automatique (raspberry) : 

### Crontab

```bash
crontab -e
*/5 * * * * cd /home/pi/Work/insa-script/scripts && /usr/bin/python3 -m venv .env && source .env/bin/activate && python -m script_pi.py >> /home/pi/Work/insa-script/log.txt 2>&1
```


### Avec un systemctl 

#### 1. Créer un fichier de service par exemple "/etc/systemd/system/insa-notes.service" 

```bash
[Unit]
Description=Script récupération notes INSA

[Service]
User=pi
WorkingDirectory=/home/pi/Work/insa-script/scripts
ExecStart=/usr/bin/python3 /home/pi/Work/insa-script/scripts/script_pi.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

#### 2.Crée un timer /etc/systemd/system/insa-notes.timer :

```bash
[Unit]
Description=Lancer le script INSA toutes les 5 minutes

[Timer]
OnBootSec=1min
OnUnitActiveSec=5min
Unit=insa-notes.service

[Install]
WantedBy=timers.target
```

### Activer et redémarrer le service : 
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now insa-notes.timer
```


## Script automatique (Macos) : 

### Étape 1 — créer un script bash

Dans le dossier projet :

nano run_notes.sh

contenu :

``` bash
#!/bin/bash
cd /Users/matheo/Work/insa-script
source .env/bin/activate
python script.py
```

Rendre exécutable :
```bash
chmod +x run_notes.sh
```


### Étape 2 — créer le fichier launchd : 
```bash
nano ~/Library/LaunchAgents/insa.notes.plist
```

contenu :
```html
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
"http://www.apple.com/DTDs/PropertyList-1.0.dtd">

<plist version="1.0">
<dict>

<key>Label</key>
<string>insa.notes</string>

<key>ProgramArguments</key>
<array>
<string>/Users/matheo/Work/insa-script/run_notes.sh</string>
</array>

<key>StartInterval</key>
<integer>1800</integer>

</dict>
</plist>
```
1800 = toutes les 30 minutes

### Étape 3 — charger le job
```bash
launchctl load ~/Library/LaunchAgents/insa.notes.plist
```

Remove process : 
```bash
launchctl remove insa.notes
```
