Utilisation d'un ESP-WROOM-32E Firebeetle.
Objectif : flasher un binaire et utiliser l'UART sans les outils natif d'esp-idf. 


## 🧩 Plan global

Le développement est découpé en **8 étapes**, chacune testable indépendamment.

---

## 🧱 Étape 0 — Prérequis techniques

Avant d’écrire du code, tu dois comprendre :
- ELF vs BIN
- Linker scripts
- Sections mémoire
- Startup code
- Flow de reset Xtensa (bases)


---

## 🧪 Étape 1 — Bootloader minimal

🎯 Objectif : **booter sans crasher**

Fonctionnalités :
- Stack valide
- Code minimal
- Boucle infinie

Résultat attendu :
- Bootloader flashé à `0x1000`
- Pas de reboot en boucle

---

## 🧪 Étape 2 — UART bas niveau

🎯 Objectif : **voir une sortie série**

- Configuration manuelle de UART0
- Accès direct aux registres
- Envoi d’un message :

➡️ Confirmation que le code s’exécute réellement.

---

## 🧪 Étape 3 — Saut vers l’application

🎯 Objectif : **chainload**

1. Lire le vecteur de reset de l’app (`0x10000`)
2. Initialiser le SP
3. Sauter vers le PC de l’application

➡️ Étape clé du boot.

---

## 🧪 Étape 4 — Format d’image simple

🎯 Objectif : **format indépendant d’ESP-IDF**

Exemple d’en-tête :

```c
struct image_header {
  uint32_t magic;
  uint32_t size;
  uint32_t entry;
  uint32_t crc;
};
```

## 🧪 Étape 5 — Protocole UART de mise à jour

🎯 **Objectif : charger une application sans `esptool.py`**

Le bootloader implémente un protocole de communication simple entre le PC (host) et l’ESP32.

### Exemple de protocole


HOST → BOOT : SYNC
BOOT → HOST : OK
HOST → BOOT : WRITE addr len data
BOOT → HOST : ACK



### Fonctionnalités à implémenter

- Framing (octet de début, longueur, payload)
- Checksum ou CRC
- Timeouts
- Gestion des erreurs (retry, abort)

Ce protocole est **entièrement personnalisable** et indépendant d’Espressif.

---

## 🧪 Étape 6 — Écriture SPI Flash

🎯 **Objectif : programmer la flash depuis le bootloader**

Le bootloader doit être capable d’écrire lui-même dans la SPI flash.

### Fonctions nécessaires

- Effacement de secteurs
- Écriture par pages
- Synchronisation SPI
- Polling de fin d’opération
- Vérification post-écriture

⚠️ Une mauvaise gestion peut corrompre l’image → prudence sur les adresses et tailles.

---

## 🧪 Étape 7 — Sécurité minimale (optionnelle)

🎯 **Objectif : éviter les firmwares invalides ou dangereux**

Améliorations possibles :

- Signature cryptographique de l’image
- Vérification d’intégrité renforcée
- Schéma double slot (A/B)
- Rollback automatique
- Watchdog pour éviter les soft-bricks

Ces mécanismes augmentent fortement la robustesse du système.

---

## 🧪 Étape 8 — Industrialisation

🎯 **Objectif : rendre le bootloader exploitable en production**

À mettre en place :

- Makefile propre (bootloader + application)
- Outil PC (script Python ou programme C)
- Documentation du protocole UART
- Mode recovery (GPIO ou timeout)

Cette étape transforme un projet expérimental en solution maintenable.
