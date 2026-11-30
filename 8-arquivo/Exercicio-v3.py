from dataclasses import dataclass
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
    try:
        cadastrar = Cliente(
        nome = input('Digite seu nome: '),
        email = input('Digite seu e-mail: '),
        telefone = input('Digite seu telefone: '))

        with open (ARQUIVO, 'a') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome}, {cadastrar.email}, {cadastrar.telefone}')
        print('Cliente cadastrado com sucesso!')
    except ValueError:
        print('Algum dado informado não está correto, tente novamente!')

def mostrar_todos_clientes():
    try:
        print('\n Todos os clientes =')
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, email, telefone = linha.strip().split(',')
                lista_clientes.append(Cliente(nome, email, telefone))
        for cliente in lista_clientes:
            print(f'Nome: {cliente.nome}')
            print(f'E-mail: {cliente.email}')
            print(f'Telefone: {cliente.telefone}')
    except FileNotFoundError:
        print('Não foram inseridos dados.')

while True:
    print('''
=== Gestão de Clientes ===

1 - Cadastrar Cliente
2 - Exibir Todos os Clientes
3 - Sair

''')

    try:
        opcao = int(input('Digite a opção desejada: '))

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
    except ValueError:
        print('Formato errado de  resposta, tente novamente!')

    input('Pressione uma tecla para continuar: ')
    os.system('cls' if os.name == 'nt' else 'clear')