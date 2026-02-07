import struct
ENTRY_ADDR = 0x40080020
LOAD_ADDR = 0X40080020

with open("bootloader.bin","rb") as f:
    code = f.read()

# ---- Image Header -----
image = bytearray()
image += struct.pack(
    "<BBBBI12x",
    0xE9,       # magic
    1,          # segments
    0x00,       # flash mode
    0x00,       # flash size/freq
    ENTRY_ADDR
)

# ----- Segement Header -----
image += struct.pack("<II", LOAD_ADDR, len(code))

# ----- Segment Data --------
image += code

# ----- Checksum --------
checksum = 0
for b in code:
    checksum ^= b

image.append(checksum & 0xff)

with open("image.bin", "wb") as f:
    f.write(image)

print("ESP32 image generated : image.bin")