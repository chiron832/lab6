#1
p = 257
g = 3
y = 121

x_found = None
for x in range(p):
    if pow(g, x, p) == y:
        x_found = x
        break

print(f"Знайдено x = {x_found}")
print(f"Перевірка: {g}^{x_found} mod {p} = {pow(g, x_found, p)}")

print()
print()
print()

#2
p_hex = (
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
    "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
    "E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
    "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3D"
    "C2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F"
    "83655D23DCA3AD961C62F356208552BB9ED529077096966D"
    "670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B"
    "E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9"
    "DE2BCBF6955817183995497CEA956AE515D2261898FA0510"
    "15728E5A8AACAA68FFFFFFFFFFFFFFFF"
)
p_2 = int(p_hex, 16)
g_2 = 2

a = 100
b = 98

A = pow(g_2, a, p_2)
B = pow(g_2, b, p_2)

S_Alice = pow(B, a, p_2)
S_Bob = pow(A, b, p_2)

print(f"Приватний ключ Аліси (a) ['d']: {a}")
print(f"Приватний ключ Боба (b) ['b']: {b}")
print(f"Відкритий ключ Аліси (A) в hex:\n{hex(A)[2:].upper()}\n")
print(f"Відкритий ключ Боба (B) в hex:\n{hex(B)[2:].upper()}\n")
print(f"Спільний секрет (S) в hex:\n{hex(S_Alice)[2:].upper()}\n")
print(f"Перевірка секретів збігається: {S_Alice == S_Bob}")

print()
print()
print()

#3
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

p = 257
g = 3
A = 201
B = 45

a_found = None
for i in range(p):
    if pow(g, i, p) == A:
        a_found = i
        break

S = pow(B, a_found, p)
print(f"[+] Знайдено приватний ключ Аліси: {a_found}")
print(f"[+] Обчислено спільний секрет S: {S}")

password = str(S).encode('utf-8')
salt = b'\x00' * 16
iterations = 200000
dklen = 32

K = hashlib.pbkdf2_hmac('sha256', password, salt, iterations, dklen)
print(f"[+] Згенеровано 256-бітний ключ AES (K) в hex: {K.hex()}")

ciphertext_hex = "febe49ef11b07faaec4a1c77cc5ab5f1bd8c4967d68092e6bd6ea8f9e928ef6f"
ciphertext = bytes.fromhex(ciphertext_hex)

cipher = AES.new(K, AES.MODE_ECB)
decrypted_padded = cipher.decrypt(ciphertext)

try:
    plaintext = unpad(decrypted_padded, AES.block_size, style='pkcs7')
    print(f"\n[!] УСПІХ! Розшифрований текст: {plaintext.decode('utf-8')}")
except Exception as e:
    print(f"\n[-] Помилка зняття падінгу. Можливо, невірно згенеровано ключ. Сирі дані: {decrypted_padded}")
