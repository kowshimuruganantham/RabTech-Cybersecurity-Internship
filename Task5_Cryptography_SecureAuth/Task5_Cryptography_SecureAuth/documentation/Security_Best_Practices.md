
# Task 5 – Cryptography, Key Management & Secure Authentication

## 1. Introduction
This project demonstrates cryptographic techniques and secure authentication using Python.

## 2. AES-256-GCM Encryption
AES-256-GCM is used to encrypt and decrypt sensitive information.
- Uses a 256-bit encryption key.
- Generates a random 12-byte nonce for each encryption.
- Provides confidentiality and authentication.
- Never reuse a nonce with the same key.

## 3. RSA-2048 Key Management
RSA-2048 is used for public-key cryptography.
- Public keys can be shared.
- Private keys must remain confidential.
- Private keys should be protected using encryption.
- Use secure key storage systems.

## 4. Digital Signatures
Digital signatures verify message authenticity and integrity.
- Uses RSA-2048.
- Uses SHA-256 hashing.
- Verifies that the message has not been modified.
- Protects against unauthorized message changes.

## 5. Bcrypt Password Hashing
Bcrypt is used for secure password storage.
- Generates a unique random salt.
- Uses a configurable work factor.
- Passwords are never stored in plaintext.
- Password verification is performed using bcrypt.checkpw().

## 6. Secure Key Storage Best Practices
- Never hardcode secret keys in source code.
- Never upload private keys to GitHub.
- Use environment variables or a secure secrets manager.
- Restrict access to sensitive key files.
- Encrypt private keys at rest.

## 7. Key Rotation Best Practices
- Establish a regular key rotation policy.
- Generate new keys securely.
- Replace old keys carefully.
- Maintain secure backups where appropriate.
- Revoke compromised keys immediately.
- Retain old decryption keys only as long as required.

## 8. Conclusion
This project demonstrates AES-256-GCM encryption,
RSA-2048 key generation, digital signatures,
and bcrypt password hashing.

These techniques help improve data confidentiality,
integrity, authenticity, and password security.
