#!/usr/bin/env python3
"""
Howl's encryption tool that provides simple encryption and decryption functionality.
This tool uses Fernet symmetric encryption from the cryptography library.
"""

import os
import getpass
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def generate_key_from_password(password: str, salt: bytes = None) -> tuple:
    """
    Generate a key from a password using PBKDF2.

    Args:
        password (str): The password to derive the key from
        salt (bytes): Salt for key derivation. If None, generates a new one.

    Returns:
        tuple: (key, salt) where key is the derived key and salt is the salt used
    """
    if salt is None:
        salt = os.urandom(16)  # Generate a random salt

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))

    return key, salt


def encrypt_message(message: str, password: str) -> tuple:
    """
    Encrypt a message using a password.
    
    Args:
        message (str): The message to encrypt
        password (str): The password to use for encryption
        
    Returns:
        tuple: (encrypted_message, salt) where encrypted_message is the encrypted data
               and salt is the salt used for key derivation
    """
    key, salt = generate_key_from_password(password)
    f = Fernet(key)
    encrypted_data = f.encrypt(message.encode())
    return encrypted_data, salt


def decrypt_message(encrypted_data: bytes, password: str, salt: bytes) -> str:
    """
    Decrypt a message using a password and salt.
    
    Args:
        encrypted_data (bytes): The encrypted data
        password (str): The password used for encryption
        salt (bytes): The salt used during encryption
        
    Returns:
        str: The decrypted message
    """
    key, _ = generate_key_from_password(password, salt)
    f = Fernet(key)
    decrypted_data = f.decrypt(encrypted_data)
    return decrypted_data.decode()


def encrypt_file(file_path: str, password: str) -> str:
    """
    Encrypt a file using a password.
    
    Args:
        file_path (str): Path to the file to encrypt
        password (str): The password to use for encryption
        
    Returns:
        str: Path to the encrypted file
    """
    with open(file_path, 'rb') as file:
        file_data = file.read()
    
    key, salt = generate_key_from_password(password)
    f = Fernet(key)
    encrypted_data = f.encrypt(file_data)
    
    # Save salt with the encrypted file
    encrypted_file_path = file_path + '.encrypted'
    with open(encrypted_file_path, 'wb') as encrypted_file:
        encrypted_file.write(salt + b'|SALT|' + encrypted_data)  # Store salt with data
    
    print(f"File encrypted and saved as: {encrypted_file_path}")
    return encrypted_file_path


def decrypt_file(encrypted_file_path: str, password: str) -> str:
    """
    Decrypt a file using a password.
    
    Args:
        encrypted_file_path (str): Path to the encrypted file
        password (str): The password used for encryption
        
    Returns:
        str: Path to the decrypted file
    """
    with open(encrypted_file_path, 'rb') as encrypted_file:
        encrypted_content = encrypted_file.read()
    
    # Extract salt and encrypted data
    parts = encrypted_content.split(b'|SALT|', 1)
    if len(parts) != 2:
        raise ValueError("Invalid encrypted file format")
    
    salt, encrypted_data = parts
    
    key, _ = generate_key_from_password(password, salt)
    f = Fernet(key)
    decrypted_data = f.decrypt(encrypted_data)
    
    # Save decrypted file
    decrypted_file_path = encrypted_file_path.replace('.encrypted', '') + '.decrypted'
    with open(decrypted_file_path, 'wb') as decrypted_file:
        decrypted_file.write(decrypted_data)
    
    print(f"File decrypted and saved as: {decrypted_file_path}")
    return decrypted_file_path


def main():
    """Main function to run the encryption tool."""
    print("=" * 50)
    print("Welcome to Howl's Encryption Tool!")
    print("=" * 50)
    print("This tool allows you to encrypt and decrypt messages and files.")
    print("Please note: This tool uses password-based encryption.")
    print()
    
    while True:
        print("Choose an option:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Encrypt a file")
        print("4. Decrypt a file")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            message = input("Enter the message to encrypt: ")
            password = getpass.getpass("Enter a password for encryption: ")
            
            try:
                encrypted_data, salt = encrypt_message(message, password)
                print(f"\nEncrypted message: {encrypted_data.decode('utf-8')}")
                print(f"Salt (save this to decrypt): {salt.hex()}")
                print("\nIMPORTANT: Save the salt value to decrypt this message later!")
            except Exception as e:
                print(f"Error encrypting message: {e}")
        
        elif choice == '2':
            encrypted_input = input("Enter the encrypted message: ")
            salt_hex = input("Enter the salt (in hexadecimal format): ")
            password = getpass.getpass("Enter the password for decryption: ")
            
            try:
                encrypted_data = encrypted_input.encode('utf-8')
                salt = bytes.fromhex(salt_hex)
                decrypted_message = decrypt_message(encrypted_data, password, salt)
                print(f"\nDecrypted message: {decrypted_message}")
            except Exception as e:
                print(f"Error decrypting message: {e}")
        
        elif choice == '3':
            file_path = input("Enter the path to the file to encrypt: ").strip()
            
            if not os.path.exists(file_path):
                print("File does not exist!")
                continue
            
            password = getpass.getpass("Enter a password for encryption: ")
            
            try:
                encrypt_file(file_path, password)
                print("File encrypted successfully!")
            except Exception as e:
                print(f"Error encrypting file: {e}")
        
        elif choice == '4':
            file_path = input("Enter the path to the encrypted file: ").strip()
            
            if not os.path.exists(file_path):
                print("File does not exist!")
                continue
            
            password = getpass.getpass("Enter the password for decryption: ")
            
            try:
                decrypt_file(file_path, password)
                print("File decrypted successfully!")
            except Exception as e:
                print(f"Error decrypting file: {e}")
        
        elif choice == '5':
            print("\nThank you for using Howl's Encryption Tool!")
            break
        
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
        
        print("\n" + "-" * 50)


if __name__ == "__main__":
    main()