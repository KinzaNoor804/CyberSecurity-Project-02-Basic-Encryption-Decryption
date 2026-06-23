# Basic Encryption and Decryption

## Project Description

This project implements a simple Caesar Cipher algorithm for text encryption and decryption.

The program accepts text and a shift key from the user, encrypts the text by shifting each letter in the alphabet, and then decrypts the encrypted text back to its original form.

## Features

* Caesar Cipher Encryption
* Caesar Cipher Decryption
* Supports uppercase letters
* Supports lowercase letters
* Preserves spaces and special characters
* User-friendly output

## Technologies Used

* Python 3
* VS Code

## How to Run

1. Open terminal.
2. Run:

```bash
python encryption_decryption.py
```

3. Enter text.
4. Enter shift key.

## Sample Output

```text
Enter text to encrypt: Hello World
Enter shift key: 4

Original Text : Hello World
Shift Key     : 4
Encrypted Text: Lipps Asvph
Decrypted Text: Hello World
```

## How It Works

* The user enters a message and a shift key.
* Each alphabetic character is shifted forward by the specified key value.
* Non-alphabetic characters such as spaces and punctuation remain unchanged.
* The encrypted text is then decrypted using the same shift key to recover the original message.

## Author

Kinza Noor
