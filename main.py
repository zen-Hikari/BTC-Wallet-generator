import secrets
import hashlib
import json
import base64
import getpass
import re

from pathlib import Path
from coincurve import PrivateKey
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


#WALLET GENERATOR


APP_NAME = "HIKARI WALLET GENERATOR"
VERSION = "1.0"
NETWORK = "Bitcoin Testnet"

# secp256k1 curve order
N = int(
    "FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFE"
    "BAAEDCE6AF48A03BBFD25E8CD0364141",
    16
)

# Testnet Legacy P2PKH version
VERSION_BYTE = b"\x6f"


# BASE58 ENCODING

def base58_encode(data):

    alphabet = (
        "123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
        "abcdefghijkmnopqrstuvwxyz"
    )

    number = int.from_bytes(data, "big")
    result = ""

    while number > 0:
        number, remainder = divmod(number, 58)
        result = alphabet[remainder] + result

    zeros = len(data) - len(data.lstrip(b"\x00"))

    return "1" * zeros + result


# HASH160

def hash160(data):

    sha256 = hashlib.sha256(data).digest()

    try:
        ripemd160 = hashlib.new(
            "ripemd160",
            sha256
        ).digest()

    except ValueError:
        raise RuntimeError(
            "RIPEMD-160 is unavailable in this Python environment."
        )

    return ripemd160


# GENERATE BITCOIN ADDRESS

def generate_address(public_bytes):

    public_hash = hash160(public_bytes)

    payload = VERSION_BYTE + public_hash

    checksum = hashlib.sha256(
        hashlib.sha256(payload).digest()
    ).digest()[:4]

    return base58_encode(payload + checksum)


# GENERATE PRIVATE KEY

def generate_private_key():

    private_number = secrets.randbelow(N - 1) + 1

    private_bytes = private_number.to_bytes(
        32,
        byteorder="big"
    )

    return private_bytes


# ENCRYPT PRIVATE KEY

def encrypt_private_key(private_bytes, password):

    salt = secrets.token_bytes(16)
    nonce = secrets.token_bytes(12)

    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )

    encryption_key = kdf.derive(password.encode("utf-8"))

    aes = AESGCM(encryption_key)

    encrypted = aes.encrypt(
        nonce,
        private_bytes,
        b"HIKARI-TESTNET-V1"
    )

    return {
        "version": VERSION,
        "algorithm": "AES-256-GCM",
        "kdf": "Scrypt",
        "salt": base64.b64encode(salt).decode(),
        "nonce": base64.b64encode(nonce).decode(),
        "encrypted_private_key": base64.b64encode(
            encrypted
        ).decode()
    }


# SAVE FILE SAFELY

def save_json(path, data):

    # Exclusive creation prevents accidental overwrite
    with path.open("x", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# CREATE WALLET

def create_wallet():

    print("\n===== CREATE NEW WALLET =====")

    name = input("Wallet owner name: ").strip()

    if not name or len(name) > 40:
        print("Invalid wallet name.")
        return

    # Safe filename
    slug = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        name.lower()
    ).strip("_")

    if not slug:
        print("Invalid wallet name.")
        return

    password = getpass.getpass(
        "Create encryption password: "
    )

    if len(password) < 12:
        print("Password must contain at least 12 characters.")
        return

    confirmation = getpass.getpass(
        "Confirm password: "
    )

    if password != confirmation:
        print("Passwords do not match.")
        return

    # Generate keys
    private_bytes = generate_private_key()

    private_key = PrivateKey(private_bytes)

    public_bytes = private_key.public_key.format(
        compressed=True
    )

    public_hex = public_bytes.hex()

    # Generate address
    address = generate_address(public_bytes)

    # Prepare encrypted keystore
    keystore = encrypt_private_key(
        private_bytes,
        password
    )

    # Public profile
    profile = {
        "wallet_name": name,
        "network": NETWORK,
        "address_type": "Legacy P2PKH",
        "bitcoin_address": address,
        "public_key": public_hex,
        "check_addres": "https://mempool.space/",
        "send btc": "https://bitcoinfaucet.uo1.net/send.php"
    }

    # File paths
    profile_path = Path(f"{slug}_profile.json")
    keystore_path = Path(f"{slug}_keystore.json")

    try:

        save_json(profile_path, profile)
        save_json(keystore_path, keystore)

    except FileExistsError:

        print("\nWallet files already exist.")
        print("Choose another name or use a different folder.")
        return

    print("\n===== WALLET CREATED =====")

    print("Owner       :", name)
    print("Network     :", NETWORK)
    print("Address     :", address)

    print("\nPublic profile:", profile_path)
    print("Encrypted key :", keystore_path)

    print("\nKeep your password safe.")
    print("If you lose it, this version cannot recover your key.")


# MAIN MENU

def main():

    while True:

        print("\n================================")
        print(APP_NAME)
        print("Version:", VERSION)
        print("Network:", NETWORK)
        print("================================")

        print("1. Create Wallet")
        print("2. Exit")

        choice = input("\nSelect: ").strip()

        if choice == "1":

            try:
                create_wallet()

            except Exception as error:
                print("\nWallet creation failed.")
                print("Error:", error)

        elif choice == "2":

            print("Exiting Hikari Wallet.")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
