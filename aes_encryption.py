
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Generate 256-bit encryption key
key = AESGCM.generate_key(bit_length=256)

# Initialize AES-GCM
aesgcm = AESGCM(key)

# Generate random nonce
nonce = os.urandom(12)

# Original message
message = b"RabTech Task 5 - Secure Encryption"

# Encryption
ciphertext = aesgcm.encrypt(nonce, message, None)

print("Original Message:", message.decode())
print("Encrypted Data:", ciphertext.hex())

# Decryption
decrypted = aesgcm.decrypt(nonce, ciphertext, None)

print("Decrypted Message:", decrypted.decode())
print("Status: Encryption and Decryption Successful!")
