import struct

ENTRY_ADDR = 0x40080000
LOAD_ADDR  = 0x40080000

with open("bin/bootloader.bin", "rb") as f:
    code = f.read()

# --- ESP32 image header (24 bytes EXACT) ---
# magic, segments, flash_mode, flash_size_freq, entry_addr, padding
image = bytearray()
image += struct.pack(
    "<BBBBI12x",
    0xE9,        # magic
    1,           # number of segments
    0x00,        # flash mode
    0x00,        # flash size/freq
    ENTRY_ADDR
)

# --- Segment header ---
image += struct.pack("<II", LOAD_ADDR, len(code))

# --- Segment data ---
image += code

# --- Checksum: 1 byte (XOR of segment data) ---
checksum = 0
for b in code:
    checksum ^= b

image.append(checksum & 0xFF)

with open("bin/image.bin", "wb") as f:
    f.write(image)

print("image.bin generated (ESP32-compatible)")
