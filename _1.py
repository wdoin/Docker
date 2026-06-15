import random
import string
import math

length = 14
alphabet = string.ascii_letters + string.digits + "!@#$%^&*"

password = []
for _ in range(length):
    password.append(random.choice(alphabet))
password = ''.join(password)

alphabet_size = len(alphabet)
entropy = length * math.log2(alphabet_size)

if entropy < 40:
    rating = "слабый"
elif entropy < 60:
    rating = "средний"
else:
    rating = "сильный"

print(f"Пароль: {password}")
print(f"Энтропия: {entropy:.1f} бит")
print(f"Стойкость: {rating}")