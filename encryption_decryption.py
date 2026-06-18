text = input("Enter text to encrypt: ")
shift = int(input("Enter shift key: "))

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result = result + chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result = result + chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result = result + char

    return result


def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result = result + chr((ord(char) - 65 - shift) % 26 + 65)
            else:
                result = result + chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            result = result + char

    return result

encryption = encrypt(text, shift)
decryption = decrypt(encryption, shift)

print("Original Text :", text)
print("Shift Key     :", shift)
print("Encrypted Text:", encryption)
print("Decrypted Text:", decryption)