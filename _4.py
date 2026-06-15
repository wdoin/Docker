text = "Прикладная информатика"
key = "гамма"

text_bytes = text.encode('utf-8')
key_bytes = key.encode('utf-8')

encrypted = []
for i in range(len(text_bytes)):
    encrypted.append(text_bytes[i] ^ key_bytes[i % len(key_bytes)])

decrypted = []
for i in range(len(encrypted)):
    decrypted.append(encrypted[i] ^ key_bytes[i % len(key_bytes)])

encrypted_text = bytes(encrypted)
decrypted_text = bytes(decrypted).decode('utf-8')

print(f"Исходный текст: {text}")
print(f"Ключ: {key}")
print(f"Зашифрованный (hex): {encrypted_text.hex()}")
print(f"Расшифрованный: {decrypted_text}")