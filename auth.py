import os
from dotenv import load_dotenv
load_dotenv()
from rich.markdown import Markdown
from rich import print
def auth()->str:
    usuarios = (os.getenv('pessoas'))
    lista_usuarios = usuarios.split(',')

    usuario_acessando = input('Quem esta acessando? ').lower().strip()
    print(Markdown('---'))
    if usuario_acessando not in lista_usuarios:
        print ('Usuario nao permitido')
        return 'nao permitido'
    else:
        return usuario_acessando