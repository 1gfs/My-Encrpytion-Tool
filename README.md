# Howl's Encryption Tool

A simple Python-based encryption tool that provides easy-to-use encryption and decryption functionality for messages and files.

## Features

- Password-based encryption/decryption for text messages
- File encryption/decryption using the same password system
- Secure key derivation using PBKDF2
- Fernet symmetric encryption for strong security

## Requirements

- Python 3.6+
- cryptography library

## Installation

1. Install the required dependencies:
   ```bash
   pip install --break-system-packages -r requirements.txt
   ```
   
   Or if using a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Usage

Run the encryption tool:
```bash
python3 encryption_tool.py
```

The tool provides a menu with the following options:

1. **Encrypt a message**: Enter a text message and password to encrypt it
2. **Decrypt a message**: Provide the encrypted message, salt, and password to decrypt
3. **Encrypt a file**: Select a file and provide a password to encrypt it
4. **Decrypt a file**: Provide the encrypted file and password to decrypt it
5. **Exit**: Quit the program

## Security Notes

- The encryption uses Fernet (AES 128 in CBC mode with HMAC for authentication)
- Passwords are securely derived to encryption keys using PBKDF2 with SHA256
- A random salt is generated for each encryption operation
- For message decryption, you need both the password AND the salt used during encryption
- Encrypted files store the salt alongside the encrypted data for convenience

## How It Works

The tool uses industry-standard cryptographic practices:

1. **Key Derivation**: Passwords are processed through PBKDF2 with 100,000 iterations
2. **Encryption**: Fernet symmetric encryption is applied to the data
3. **Salts**: Random salts ensure that identical plaintexts produce different ciphertexts

## Example

To encrypt a message:
1. Choose option 1
2. Enter your message: "Hello, this is secret!"
3. Enter a password: "mypassword123"
4. The tool will output the encrypted message and the salt (save this to decrypt!)

To decrypt the message later:
1. Choose option 2
2. Enter the encrypted message from step 4 above
3. Enter the salt from step 4 above
4. Enter the password "mypassword123"
5. The original message will be displayed

## Files

- `encryption_tool.py`: Main encryption application
- `requirements.txt`: Python dependencies
- `sample.txt`: Sample file for testing
- `demo.py`: Demonstration script
- `test_encryption.py`: Unit tests for the encryption functions

## License

This project is free to use and modify.