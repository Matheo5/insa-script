import pyotp

secret = "Z5LRVXN3XNPEASGP3FUG2ACLSTSINXET"  # base32
totp = pyotp.TOTP(secret)
code = totp.now()
print("Code 2FA actuel :", code)