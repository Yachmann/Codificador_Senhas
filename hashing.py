from cryptography.fernet import Fernet
import base64
import hashlib
from rich import print
from rich.markdown import Markdown
import csv


def hash(user:str)->None:

    print('INICIANDO PROCESSO DE CRIAR SENHA ...\n')
    def gerar_chave(senha):
        hash = hashlib.sha256(senha.encode()).digest()
        return base64.urlsafe_b64encode(hash)

    senha_mestra = input("Senha mestra: ")
    chave = gerar_chave(senha_mestra)
    fernet = Fernet(chave)
    usuario = user
    print(Markdown('---'))
    local = input('Insira o local da sua senha: ')

    print(Markdown('---'))
    segredo = input('Insira a senha secreta para o local digitado: ')

    token_local = fernet.encrypt(local.encode()).decode()
    token_senha = fernet.encrypt(segredo.encode()).decode()
    token_usuario = fernet.encrypt(usuario.encode()).decode()



    with open("senhas.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([token_local, token_senha, token_usuario])
        
        
    decidindo = True
    while decidindo == True:
        vai_inserir_mais = input('Vai inserir mais uma senha ?')
        if vai_inserir_mais.lower()  in ['nao', 'não']:
            decidindo = False
            mais_uma_senha = False
        elif vai_inserir_mais.lower()  in ['sim','claro']:
            decidindo = False
        else:
            decidindo = True
        
        

    print("Senha criptografada e salva.")
