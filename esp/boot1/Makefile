TOOLCHAIN = extensa-esp-elf
CC = $(TOOLCHAIN)-gcc
OBJCOPY = $(TOOLCHAIN) -objcopy

CFLAGS = -nostdlib -ffreestanding -02 -Wall
LDFLAGS = -T linker.ld -nostdlib

all: bootloader.bin

bootloader.elf: start.S bootloader.c linker.ld
	$(CC) $(CFLAGS) start.S bootloader.c -o $@ $(LDFLAGS)

bootloader.bin: bootloader.elf
	$(OBJCOPY) -0 binary $< $@

clean:
	rm -f *.elf *.bin