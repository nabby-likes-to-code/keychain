import argparse
import getpass
from . import module
from . import security

def main():
    if not module.__password_exists__():
        print("Password not found. Setting up...")
        sup = module.__setup_password__()
        if not sup:
            print("Could not create password file.")
            exit(1)
    if not module.__json_exists__():
        sup = module.__setup_json__()
        if not sup:
            print("Could not create JSON file.")
            exit(1)

    parser = argparse.ArgumentParser(
        description="k3yh41n - encrypted key manager."
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("change-pass", help="Changes your password.")
    
    args = parser.parse_args()

    if args.command == "change-pass":
        change = security.__change_pass__()
        if not change:
            print("Password not changed.")
            exit(1)
        print("Password changed.")
        exit(0)


        
if __name__ == "__main__":
    main()


