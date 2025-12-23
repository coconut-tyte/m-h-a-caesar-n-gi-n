text = input("Nhập văn bản cần mã hóa: ")
key = int(input("Nhập số dịch (key): "))

result = ""

for ch in text:
    if ch.isalpha():
        new_char = chr((ord(ch) - ord('a') + key) % 26 + ord('a'))
        result += new_char
    else:
        result += ch

print("Văn bản sau khi mã hóa:", result)
