


def check()->str:
    while True:
        quer_inserir_senha = input('PARA INSERIR SENHA DIGITE 1, PARA VER AS SENHAS DIGITE 2:')
        if quer_inserir_senha == str(1) or quer_inserir_senha == str(2):
            break
    if quer_inserir_senha == str(1):
        return 'inserir'
    else: return 'visualizar'
    