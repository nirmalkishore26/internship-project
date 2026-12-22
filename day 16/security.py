from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def hash_password(password: str):
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password
    )
password = "hello123"

hashed = hash_password(password)

print("Original:", password)
print("Hashed:", hashed)
print("Verified:", verify_password(password, hashed))
print("Wrong password:", verify_password("wrong123", hashed))