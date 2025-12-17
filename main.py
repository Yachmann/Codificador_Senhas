from unhash import unhash
from hashing import hash
from auth import auth
from check import check


def main():
    usuario_acessando = auth()
    if usuario_acessando == 'nao permitido':
        return
    objetivo_usuario = check()
    if objetivo_usuario == 'inserir':
        hash(usuario_acessando)
        unhash(usuario_acessando)
    else:
        unhash(usuario_acessando)


if __name__ == "__main__":
    main()
