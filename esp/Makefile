CC = xtensa-esp32-elf-gcc
CFLAGS = -mlongcalls -nostdlib -T esp32.ld  # Fichier de linkage (à fournir)
TARGET = firmware.elf

all: $(TARGET)

%.elf: %.c
	$(CC) $(CFLAGS) -o $@ $<

clean:
	rm -f $(TARGET)
