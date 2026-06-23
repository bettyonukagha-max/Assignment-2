# Function to encrypt a name
def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:

        if char.isupper():
            new_char = chr((ord(char) - ord('A') + key) % 26 + ord('A'))
            encrypted += new_char

        elif char.islower():
            new_char = chr((ord(char) - ord('a') + key) % 26 + ord('a'))
            encrypted += new_char

        else:
            encrypted += char

    # Reverse if key is even
    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


# Function to decrypt
def decrypt_name(encrypted_text, key):

    # Undo reverse if key is even
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:

        if char.isupper():
            new_char = chr((ord(char) - ord('A') - key) % 26 + ord('A'))
            decrypted += new_char

        elif char.islower():
            new_char = chr((ord(char) - ord('a') - key) % 26 + ord('a'))
            decrypted += new_char

        else:
            decrypted += char

    return decrypted


# Main Program

name = "Blessing Betty"

first_name = name.split()[0]
key = len(first_name)

encrypted = encrypt_name(name, key)
decrypted = decrypt_name(encrypted, key)

print("Original Name :", name)
print("Key :", key)
print("Encrypted :", encrypted)
print("Decrypted :", decrypted)