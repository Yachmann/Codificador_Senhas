from cryptography.fernet import Fernet
import base64
import hashlib
import csv
from rich.markdown import Markdown
from rich import print


def unhash(usuario_acessando:str)->None:
    def gerar_chave(senha):
        hash = hashlib.sha256(senha.encode()).digest()
        return base64.urlsafe_b64encode(hash)

    senha_mestra = input("Senha mestra: ").lower().strip()
    chave = gerar_chave(senha_mestra)

    fernet = Fernet(chave)
    
    print(Markdown('---'))
    print(Markdown('---'))


    print(f'Pegando senhas para : {usuario_acessando} ')
    print(Markdown('---'))
    print(Markdown('---'))

    with open("senhas.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        
        for local_enc,senha_enc, usuario_enc in reader:
            local = fernet.decrypt(local_enc.encode()).decode()
            senha = fernet.decrypt(senha_enc.encode()).decode()
            usuario = fernet.decrypt(usuario_enc.encode()).decode()
            if usuario == usuario_acessando:
                print(f'Local: {local} {'-' * 15 } Senha: {senha} \n ')
                print(Markdown('---'))
