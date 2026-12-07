# free signals: https://194-242-56-10.sslip.io/m/gh
from cryptography.fernet import Fernet
key = Fernet.generate_key()
print(key.decode())