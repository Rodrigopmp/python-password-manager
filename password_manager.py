
import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend


def load_or_create_salt(path='chave.key'):
    if not os.path.exists(path):
        salt = os.urandom(16)
        with open(path, 'wb') as f:
            f.write(salt)
        return salt
    with open(path, 'rb') as f:
        return f.read()


def derive_key(password: bytes, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=390000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password))


pwd = input("insira sua senha-mestre: ")
salt = load_or_create_salt()
key = derive_key(pwd.encode(), salt)
fer = Fernet(key)


def ver():
    if not os.path.exists('passwords.txt'):
        print('Nenhuma senha salva ainda.')
        return
    with open('passwords.txt', 'r', encoding='utf-8') as f:
        for line in f:
            data = line.rstrip('\n')
            if ' | ' not in data:
                continue
            user, passw = data.split(' | ')
            try:
                senha = fer.decrypt(passw.encode()).decode()
            except Exception:
                senha = '<erro ao descriptografar>'
            print('Nome da conta: ', user, ' | Senha: ', senha)


def adicionar():
    name = input('Nome da conta: ')
    password = input('Senha da conta: ')

    token = fer.encrypt(password.encode()).decode()
    with open('passwords.txt', 'a', encoding='utf-8') as f:
        f.write(name + ' | ' + token + '\n')


while True:
    mode = input('Gostaria de adicionar nova senha ou ver a senha atual? (adicionar/ver/sair): ')
    if mode == 'sair':
        break
    elif mode == 'ver':
        ver()
    elif mode == 'adicionar':
        adicionar()
    else:
        print('modo inválido, tente novamente.')
