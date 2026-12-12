
import bcrypt

# Sample password
password = b"RabTech@Task5"

# Generate a random salt
salt = bcrypt.gensalt(rounds=12)

# Hash the password
hashed_password = bcrypt.hashpw(password, salt)

print("Bcrypt Password Hashing Successful!")
print("Password: Stored Securely (Not Displayed)")
print("Hash Generated: Yes")
print("Work Factor: 12")

# Verify the password
if bcrypt.checkpw(password, hashed_password):
    print("Password Verification: SUCCESS")
else:
    print("Password Verification: FAILED")

# Verify an incorrect password
wrong_password = b"WrongPassword"

if bcrypt.checkpw(wrong_password, hashed_password):
    print("Incorrect Password Test: FAILED")
else:
    print("Incorrect Password Test: SUCCESS (Rejected)")
