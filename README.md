# Secure Password Manager

## Overview

This project is a command-line password manager built using Python.

It allows users to securely store, retrieve, list, and delete passwords using encryption. Passwords are encrypted before storage using the Fernet encryption system from the cryptography library.

---

## Features

- Secure password encryption
- Add new credentials
- Retrieve saved passwords
- Delete stored credentials
- List all saved services
- JSON-based storage
- Command-line interface

---

## Technologies Used

- Python 3
- cryptography
- argparse
- json

---

## Installation

Install the required package:

```bash
pip3 install cryptography
```

---

## Usage

### Add Password

```bash
python3 password_manager.py add gmail username password123
```

### Retrieve Password

```bash
python3 password_manager.py get gmail
```

### List Services

```bash
python3 password_manager.py list
```

### Delete Password

```bash
python3 password_manager.py delete gmail
```

---

## Files

- `password_manager.py` → Main application
- `passwords.json` → Stores encrypted passwords
- `secret.key` → Encryption key

---

## Learning Outcomes

- Encryption basics
- Secure password handling
- File handling with JSON
- Command-line application development
- Python package usage