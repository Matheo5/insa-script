## boot1/: 
Ce dossier comprend les éléments de base pour flasher l'esp32 (firebeetle WROOM-32E).
Makefile : 
Contient les commandes à executer pour générer le fichier bootloader.bin et bootloader.elf à partir des fichiers bootloader.c, linker.ld et start.S
==> génération de bootloader.elf : >> "xtensa-esp-elf-gcc -nostdlib -ffreestanding -O2 -Wall -mlongcalls start.S bootloader.c -o bootloader.elf -T linker.ld -nostdlib"
==> génération du fichier bootloader.bin : >> "xtensa-esp-elf-objcopy -O binary bootloader.elf bootloader.bin"