
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

# Generate RSA-2048 private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Extract public key
public_key = private_key.public_key()

# Serialize private key
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)

# Serialize public key
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

print("RSA-2048 Key Generation Successful!")
print("Private Key: Generated")
print("Public Key: Generated")
print("Key Size: 2048 bits")
print("Status: SUCCESS")
