# KEYCHAIN
A small python utility for storing encrypted keys.
This was built to learn encryption and security in Python, so use at your own risk. Vulnerabilities may be present.

## Features
- Argon2 and Scrypt password hashing.
- Encrypted JSON storage using 'cryptography.fernet'

## Installation
Clone the repo or download the source, then install:

```bash
pip install .
```
A CLI command is used to set-up and change passwords. 
Run it with: 
```bash
keychain
```
or
```bash
keychain change-pass
```
Running the CLI is required atleast once to properly set up a password for encryption. (Unless you create your own CLI)
On the inital run, the script should notice there is no password or JSON file, and create one before prompting you to set up a password.

You use keychain directly in Python:
```py
from keychain import module

# add a key to the JSON file
module.add_key("hackmud-chat-api", "<my-api-key>")

# retrieve keys from the JSON file
keys = module.get_keys()

# retrieve specific key
keys = module.get_keys("hackmud-chat-api")

# remove key
module.remove_key("hackmud-chat-api")
```
