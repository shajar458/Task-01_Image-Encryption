def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char

    return result


print("=== Caesar Cipher Program ===")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Choose an option (1/2): ")
message = input("Enter the message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    print("Encrypted Message:", caesar_cipher(message, shift, "encrypt"))
elif choice == "2":
    print("Decrypted Message:", caesar_cipher(message, shift, "decrypt"))
else:
    print("Invalid choice!")
