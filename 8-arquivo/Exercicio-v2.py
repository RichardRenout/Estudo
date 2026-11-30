from dataclasses import dataclass
import os
os.system('cls' if os.name == 'nt' else 'clear')

@dataclass
class Clientes:
    nome: str
    idade: int
    altura: float

ARQUIVO = 'dados_cliente.cvs'
QUANTIDADE_CLIENTES = 2
lista_clientes = []

def salvar_cliente(novo_cliente):
    with open(ARQUIVO, 'a') as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n')
    print('Cliente salvo com sucesso!\n')

def ler_dados_clientes():
    with open(ARQUIVO, 'r') as arquivo_clientes:
        for linha in arquivo_clientes:
            nome, idade, altura = linha.strip().split(',')
            lista_clientes.append(Clientes(
                nome = nome, idade = int(idade), altura = float(altura)
            ))

    print('Exibindo dados dos clientes: ')
    for cliente in lista_clientes:
        print(f'Nome: {nome}')
        print(f'Idade: {idade}')
        print(f'Altura: {altura}')
        print('=============')

novo_cliente = Clientes(
    nome = input('Digite seu nome: '),
    idade = int(input('Digite sua idade: ')),
    altura = float(input('Digite sua altura: '))
)
lista_clientes.append(novo_cliente)
salvar_cliente(lista_clientes)
ler_dados_clientes