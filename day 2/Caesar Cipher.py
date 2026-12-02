
def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord("A") if char.isupper() else ord("a")

            new_char = chr(
                (ord(char) - start + shift) % 26 + start
            )

            result += new_char
        else:
            result += char

    return result


print("1. Encrypt")
print("2. Decrypt")

choice = input("Choose an option: ")

text = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    result = caesar_cipher(text, shift, "encrypt")
    print("Encrypted:", result)

elif choice == "2":
    result = caesar_cipher(text, shift, "decrypt")
    print("Decrypted:", result)

else:
    print("Invalid choice")
