import random
import os

# Programa que desenvolve 2 numeros e o programa deve apresentar um menu com as opções. soma, subtração, multiplicação e divisão
# O programa deve executar a opção selecionada e exibir o resultado na tela

def soma(a,b):
    r = a + b
    return r

def subtracao(a,b):
    r = a - b
    return r

def multiplicacao(a,b):
    r = a * b
    return r

def divisao(a,b):
    r = a / b
    return r 

os.system("cls")
print("-----MENU DE OPÇÕES----- \n[1] - Soma\n[2] - Subtração\n[3] - Multiplicação\n[4] - Divisão")
opcao =  int(input("Escolha uma opção: "))

num1 = random.randint(1,10)
num2 = random.randint(1,10)


match opcao:
    case 1:
        #calcula soma
        resposta = soma(num1,num2)
        print(f"A soma de {num1} e {num2} é {resposta}")
    case 2:
        # calcula subtração
        resposta = subtracao(num1,num2)
        print(f"A subtração de {num1} e {num2} é {resposta}")
    case 3:
        #calcula multiplicação
        resposta = multiplicacao(num1,num2)
        print(f"A multiplicação de {num1} e {num2} é {resposta}")
    case 4:
        #calcula divisão
        resposta = divisao(num1,num2)
        print(f"A divisão de {num1} e {num2} é {resposta}")
    case _:
        print("Opção Invalida!!!!!!!!!!!!!!!")