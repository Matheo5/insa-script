# ===== Toolchain =====
TOOLCHAIN = xtensa-esp-elf
CC       = $(TOOLCHAIN)-gcc
OBJCOPY  = $(TOOLCHAIN)-objcopy

# ===== Dossiers =====
SRC_DIR     = src
MEM_DIR     = memory
BUILD_DIR   = build
BIN_DIR     = bin

INCLUDE_DIR = src

# ===== Fichiers =====
SRCS = \
	$(SRC_DIR)/bootloader.c \
	$(SRC_DIR)/uart.c \
	$(MEM_DIR)/start.S

OBJS = $(SRCS:%.c=$(BUILD_DIR)/%.o)
OBJS := $(OBJS:%.S=$(BUILD_DIR)/%.o)

LINKER = $(MEM_DIR)/linker.ld

ELF = $(BIN_DIR)/bootloader.elf
BIN = $(BIN_DIR)/bootloader.bin

# ===== Flags =====
CFLAGS = -nostdlib -ffreestanding -O2 -Wall -mlongcalls \
         -mtext-section-literals \
         -Isrc

LDFLAGS = -T $(LINKER) -nostdlib

# ===== Règles =====
all: $(BIN)

# Crée les dossiers si nécessaires
$(BUILD_DIR) $(BIN_DIR):
	mkdir -p $@

# Compilation C
$(BUILD_DIR)/%.o: %.c | $(BUILD_DIR)
	mkdir -p $(dir $@)
	$(CC) $(CFLAGS) -c $< -o $@

# Compilation ASM
$(BUILD_DIR)/%.o: %.S | $(BUILD_DIR)
	mkdir -p $(dir $@)
	$(CC) $(CFLAGS) -c $< -o $@

# Link
$(ELF): $(OBJS) | $(BIN_DIR)
	$(CC) $(OBJS) -o $@ $(LDFLAGS)

# ELF -> BIN
$(BIN): $(ELF)
	$(OBJCOPY) -O binary $< $@

clean:
	rm -rf $(BUILD_DIR) $(BIN_DIR)

.PHONY: all clean
