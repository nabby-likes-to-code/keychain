from argon2 import PasswordHasher
from getpass import getpass
import os
from pathlib import Path
from cryptography.fernet import Fernet
import json
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import base64

CONFIG_DIR = Path.home() / ".keychain"
CONFIG_DIR.mkdir(exist_ok=True)

PASSWORD_FILE = CONFIG_DIR / "pwd.hash"

API_STORAGE = CONFIG_DIR / "api-keys.json"

ph = PasswordHasher()

    
def __derive_key__(password, salt):
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )
    key = kdf.derive(password.encode())
    return base64.urlsafe_b64encode(key)



def __verify_password__(pw):
    print("Reading from password file...")
    try:
        phash = PASSWORD_FILE.read_text()
        print("Read from file. Checking input...")
        return ph.verify(phash, pw)
    except Exception as e:
        print("Error: ", e)
        return False

    
def __change_pass__():
    print("Verifying old password...")
    verify = __input_password__()
    if not verify:
        print("Incorrect password.") 
        return False
    new_pw = getpass("Enter your new password: ")
    new_pwConfirm = getpass("Re-enter the new password: ")
    if new_pw != new_pwConfirm:
        print("Passwords do not match.")
        return False
    print("Hashing new password: ")
    nphash = ph.hash(new_pw)
    try:
        print("Hash complete. Saving new password...")
        PASSWORD_FILE.write_text(nphash)
    except Exception as e:
        print("Error: ", e)
        return False
    print("Checking password hash has been written...")
    if PASSWORD_FILE.read_text() == nphash:
        print("Password hash written.")
        return True
    print("Password hash not written.")
    return False
    


def __input_password__():
    password = getpass("Please enter your password. ")
    verification = __verify_password__(password)
    if verification == False:
        print("Could not authenticate.")
    else:
        print("Authenticated.")
        return password
    return False

def __encrypt_api_key__(api_key, password):
    salt = os.urandom(16)
    fernet_key = __derive_key__(password, salt)
    f = Fernet(fernet_key)
    token = f.encrypt(api_key.encode())
    return {
        "salt": base64.b64encode(salt).decode(),
        "token": token.decode()     
    }

def __decrypt_api_key__(entry, password):
    salt = base64.b64decode(entry["salt"])
    token = entry["token"].encode()
    fernet_key = __derive_key__(password, salt)
    f = Fernet(fernet_key)
    return f.decrypt(token).decode()




    

                