from PIL import Image
import numpy as np

img = Image.open("input.png").convert("RGB")
pixels = np.array(img, dtype=np.uint8)

message = "Привет!"

bits = []
for byte in message.encode('utf-8'):
    for i in range(8):
        bits.append((byte >> (7 - i)) & 1)

bits += [0] * 8

flat = pixels.reshape(-1, 3)

for i in range(len(bits)):
    flat[i // 3][i % 3] = (flat[i // 3][i % 3] & 0xFE) | bits[i]

stego_pixels = flat.reshape(pixels.shape)
stego_img = Image.fromarray(stego_pixels)
stego_img.save("output.png")

extracted_bits = []
flat2 = stego_pixels.reshape(-1, 3)
for i in range(len(bits)):
    extracted_bits.append(flat2[i // 3][i % 3] & 1)

extracted_bytes = []
for i in range(0, len(extracted_bits) - 8, 8):
    byte = 0
    for j in range(8):
        byte = (byte << 1) | extracted_bits[i + j]
    if byte == 0:
        break
    extracted_bytes.append(byte)

extracted_message = bytes(extracted_bytes).decode('utf-8')

print(f"Исходное сообщение: {message}")
print(f"Извлечённое сообщение: {extracted_message}")

diff = np.abs(pixels.astype(int) - stego_pixels.astype(int)).max()
print(f"Максимальное изменение пикселя: {diff}")