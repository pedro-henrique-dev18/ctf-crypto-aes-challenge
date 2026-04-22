
from Crypto.Cipher import AES
import base64

key = b"thisisabadkey123" 

iv = b"1234567890abcdef" 

flag = b"fatecou{cripto_nao_e_so_fazer_cifrar}"

cipher = AES.new(key, AES.MODE_CBC, iv)
ciphertext = cipher.encrypt(flag.ljust(48, b'\x00')) 

with open("output.txt", "w") as f:
    f.write(base64.b64encode(ciphertext).decode())
