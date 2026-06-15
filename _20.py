import random

if __name__ == "__main__":
    p = 999983
    g = 5
    print(f"Параметры: p = {p}, g = {g}")

    x = random.randint(2, p-2)
    h = pow(g, x, p)
    print(f"Секретный ключ: x = {x}")
    print(f"Открытый ключ: h = {h}")

    a = 42
    b = 7
    print(f"Числа: a = {a}, b = {b}")
    print(f"Произведение: a * b = {a * b}")

    k = random.randint(2, p-2)
    c1_a = pow(g, k, p)
    c2_a = (a * pow(h, k, p)) % p
    ca = (c1_a, c2_a)
    print(f"Шифротекст E(a) = {ca}")

    k = random.randint(2, p-2)
    c1_b = pow(g, k, p)
    c2_b = (b * pow(h, k, p)) % p
    cb = (c1_b, c2_b)
    print(f"Шифротекст E(b) = {cb}")

    prod_c1 = (c1_a * c1_b) % p
    prod_c2 = (c2_a * c2_b) % p
    prod_cipher = (prod_c1, prod_c2)
    print(f"Произведение шифротекстов: E(a) ⊗ E(b) = {prod_cipher}")

    s = pow(prod_c1, x, p)
    inv_s = pow(s, -1, p)
    decrypted_prod = (prod_c2 * inv_s) % p
    print(f"Расшифрованное произведение: {decrypted_prod}")