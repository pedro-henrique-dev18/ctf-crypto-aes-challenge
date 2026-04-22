from Crypto.Cipher import AES
import base64

# Mesma chave e IV usados na cifragem
key = b"thisisabadkey123"
iv = b"1234567890abcdef"

# Ciphertext base64 (copiado de output.txt)
b64_ciphertext = "+7ny1vljwKEpAuv6IUg4VaGRZbhFSXi1XByWhB6wGEFCH5mVSYTVNc0vka3ASsj/"
ciphertext = base64.b64decode(b64_ciphertext)

# Cria o objeto AES
cipher = AES.new(key, AES.MODE_CBC, iv)

# Decifra
decrypted = cipher.decrypt(ciphertext)

# Remove padding com zeros (\x00)
flag = decrypted.rstrip(b'\x00')

# Exibe a flag
print(flag.decode())
