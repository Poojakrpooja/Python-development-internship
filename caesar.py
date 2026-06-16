text = input("Enter your PlainText: ")
key = int(input("Enter the Key: "))
if key < 0:
    print("INVALID INPUT")
    exit()
cipher_text = ""
for ch in text:
    ascii_val = ord(ch)   
    if ascii_val >= 65 and ascii_val <= 90:
        new_val = ((ascii_val - 65 + key) % 26) + 65
        cipher_text += chr(new_val)
    elif ascii_val >= 97 and ascii_val <= 122:
        new_val = ((ascii_val - 97 + key) % 26) + 97
        cipher_text += chr(new_val)
    elif ascii_val >= 48 and ascii_val <= 57:
        new_val = ((ascii_val - 48 + key) % 10) + 48
        cipher_text += chr(new_val)
    else:
        cipher_text += ch

print("The encrypted text is:", cipher_text)