from . import security
sec = security
import json

__all__ = ["get_keys", "add_key", "remove_key"]


def add_key(service,key):
    print("Opening JSON file...")
    with open(sec.API_STORAGE, "r") as f:
        apijson = sec.json.load(f)
    print("JSON loaded.")
    confirm = __confirm_choice__("adding key for service: " + service)
    if not confirm:
        print("Did not add key.")
        return False 
    else:
        print("Attempting to add key.")
        try:
            print("Authenticating...")
            password = sec.__input_password__()
            if not password:
                print("Incorrect password. Did not add key.")
                return False
            apijson[service] = sec.__encrypt_key__(key, password)
            print("Adding key....")
            with open(sec.API_STORAGE, "w") as f:
                sec.json.dump(apijson, f)
        except Exception as e:
            print("Error trying to write to file: ", e)
            print("Did not add key.")
            return False
        print("Verifying file write was successfull...")
        with open(sec.API_STORAGE, "r") as f:
            apijson = sec.json.load(f)
        if not apijson[service]:
            print("File write was unsuccessful.")
            return False
        return True
            
def get_keys(service=None):
    password = sec.__input_password__()
    if not password:
        print("Incorrect password.")
        return None

    print("Opening JSON file...")
    try:
        with open(sec.API_STORAGE, "r") as f:
            keyJSON = sec.json.load(f)
    except Exception as e:
        print("Error:", e)
        return {}

    # Single service
    if service is not None:
        entry = keyJSON.get(service)
        if entry is None:
            print("Service not found.")
            return None
        return {service: sec.__decrypt_key__(entry, password)}

    # All services
    return {
        svc: sec.__decrypt_key__(entry, password)
        for svc, entry in keyJSON.items()
    }

def remove_key(service):
    if not service:
        print("No service to remove was provided.")
        return False
    print("Opening JSON file...")
    try:
        with open(sec.API_STORAGE, "r") as f:
            keyJSON = sec.json.load(f)
    except Exception as e:
        print("Error: ", e)
        return False
    if service not in keyJSON:
        print(f"Key for service '{service}' does not exist in file.")
        return False
    keyJSON.pop(service)
    print("Re-writing to JSON file.")
    try:
        with open(sec.API_STORAGE, "w") as f:
            sec.json.dump(keyJSON, f)
    except Exception as e:
        print("Error: ", e)
        return False
    print("Write successful.")
    return True

def __password_exists__():
    print("Checking if password file exists...")

    if not sec.PASSWORD_FILE.exists():
        print("Password file does not exist.")
        return False

    phash = sec.PASSWORD_FILE.read_text().strip()

    if not phash:
        print("Password file is empty.")
        return False

    if not phash.startswith("$argon2"):
        print("Password file does not contain a valid Argon2 hash.")
        return False

    print("Password file exists and contains a valid hash.")
    return True

def __json_exists__():
    print("Checking if JSON exists...")
    if not sec.API_STORAGE.exists():
        print("JSON file does not exist.")
        return False
    
    try:
        with open(sec.API_STORAGE, "r", encoding="utf-8") as f:
            json.load(f)
        print("JSON file exists.")
        return True
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("JSON file is malformed.")
        return False


def __confirm_choice__(query):
    confirmation = input("Confirm " + query + "? [Y\\n]")
    answered = False
    while not answered:
        if confirmation == "Y":
            answered = True
            return True
        if confirmation == "n":
            answered = True
            return False
        print("Invalid input.")
        confirmation = input("Confirm " + query + "? [Y\\n]")

def __setup_json__():
    print("Setting up JSON file.")
    try:
        print("Opening JSON for writing...")
        with open(sec.API_STORAGE, "w") as f:
            print("Dumping empty JSON...")
            sec.json.dump({}, f)
        print("Setup complete.")
        return True
    except Exception as e:
        print("Error: ", e)
        return False
    
def __setup_password__():
    password = sec.getpass("Enter a password for key encryption.\nPlease remember this password, as it will be required often.\n")
    passConfirm = sec.getpass("Re-enter password: ")
    if password != passConfirm: 
        print("Passwords do not match.")
        return False
    print("Hashing password...")
    phash = sec.ph.hash(password)
    try:
        print("Hash complete. Saving password...")
        sec.PASSWORD_FILE.write_text(phash)
    except Exception as e:
        print("Error: ", e)
        return False
    print("Checking password hash has been written...")
    if sec.PASSWORD_FILE.read_text() == phash:
        print("Password hash written.")
        return True
    print("Password hash not written.")
    return False
    
