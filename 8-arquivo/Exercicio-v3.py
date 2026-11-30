from dataclasses 
import os
os.system('cls' if os.name == 'nt' else 'clear')

ARQUIVO = 'gestao_clientes.csv'

@dataclass
class Cliente:
    nome: str
    idade: str
    telefone: str

def salvar_cliente():
    print('\n = Cadastrar cliente =')

def mostrar_todos_clientes():
    print('\n Todos os clientes =')

while True:
    print('''
=== Gestão de Clientes ===

1 - Cadastrar Cliente
2 - Exibir Todos os Clientes
3 - Sair

''')

    opcao = int('Digite a opção desejada: ')
    print()
    match opcao:
        case 1:
            salvar_cliente()
        case 2:
            mostrar_todos_clientes()
        case 3:
            exit()
        case _:
            print('\n Opcção inválida, tente novamente')

    input('Pressione uma tecla para continuar: ')
    os.system('cls' if os.name == 'nt' else 'clear')
