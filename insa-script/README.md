Ce depot a pour objectif de créer un script pour notifier lors de l'ajout d'une note sur le site 
de relevé de note insa rennes (https://mdw.insa-rennes.fr/inscriptions?continue). 

lib python : 

- pyotp (2FA)
- selenium (open safari)


## Script automatique : 

1️⃣ Méthode recommandée : launchd (le planificateur de macOS)

C’est l’équivalent du cron mais version Apple. C’est fiable et fait pour ça.

Étape 1 — créer un script bash

Dans ton dossier projet :

nano run_notes.sh

contenu :

#!/bin/bash
cd /Users/matheo/Work/insa-script
source .env/bin/activate
python script.py

rends-le exécutable :

chmod +x run_notes.sh
Étape 2 — créer le fichier launchd
nano ~/Library/LaunchAgents/insa.notes.plist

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

Étape 3 — charger le job
launchctl load ~/Library/LaunchAgents/insa.notes.plist

et c’est fini.

Ton script s’exécutera toutes les 30 minutes automatiquement.