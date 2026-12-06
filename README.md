# Hikari Wallet BTC Generator

A simple Python-based Bitcoin Testnet wallet generator with local encrypted private key storage.

Hikari Wallet Generator is an educational project designed to explore Bitcoin wallet generation, cryptography, key management, and secure local storage using Python.

## Features

- Generate cryptographically secure private keys.
- Derive compressed public keys using the secp256k1 curve.
- Generate Bitcoin Testnet Legacy (P2PKH) addresses.
- Encrypt private keys using AES-256-GCM.
- Derive encryption keys using Scrypt.
- Save wallet information in local JSON files.
- Create a local wallet profile with a custom name.
- Terminal-based interface (CLI).

## Network

**Bitcoin Testnet Only**

This project currently generates Legacy P2PKH Testnet addresses.

It is not designed for Bitcoin Mainnet.

## Requirements

- Python 3.10 or newer
- coincurve
- cryptography

## Installation

Clone the repository:

```bash
git clone https://github.com/zen-Hikari/BTC-Wallet-generator.git
```

Navigate to the project directory:

```bash
cd BTC-Wallet-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python main.py
```

Select the Create Wallet option and follow the instructions.

The application will ask for:

1. Wallet owner name.
2. Encryption password.
3. Password confirmation.

After successful generation, two JSON files will be created:

- `wallet_profile.json` — Contains public wallet information.
- `wallet_keystore.json` — Contains the encrypted private key.

Actual filenames are based on the wallet owner's name.

## Security

Hikari Wallet Generator uses:

- Python `secrets` for secure random number generation.
- secp256k1 for public and private key operations.
- Scrypt for password-based key derivation.
- AES-256-GCM for private key encryption.
- Random salt and nonce for encryption.

Private keys are generated and encrypted locally.

**Important security notes:**

- Never share your private key or wallet password.
- Do not upload wallet keystore files to GitHub.
- Keep backups of your wallet files in a secure location.
- Losing the encryption password means the encrypted private key cannot currently be recovered through this version.
- This project has not undergone an independent security audit.

## Current Limitations

Hikari Wallet Generator v1.0 does not yet support:

- Wallet recovery and decryption.
- Balance checking.
- Transaction history.
- Bitcoin transaction signing and broadcasting.
- Address ownership verification.
- Bitcoin Mainnet.

These features may be considered for future versions.

## Disclaimer

This project is intended for educational and development purposes only.
It is not an audited or production-ready Bitcoin wallet.
**Do not use this software to store real Bitcoin or other valuable assets.**
The developer is not responsible for loss of funds, private keys, passwords, or wallet data resulting from the use of this software.

---
