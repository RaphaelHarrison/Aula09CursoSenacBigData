def dobro(a):
    r = a * 2
    return r

def triplo(a):
    r = a * 3
    return r

def quadrado(a):
    r = a * a
    return r

def metade(a):
    r = a / 2
    return r  


n = int(input("Informe um número: "))

print("-----MENU DE OPÇÕES----- \n[1] - Dobro\n[2] - Triplo\n[3] - Quadrado\n[4] - Metade")
opcao =  int(input("Escolha uma opção: "))

match opcao:
    case 1:
        #calcula dobro
        resposta = dobro(n)
        print(f"O dobro de {n} é {resposta}")
    case 2:
        # calcula triplo
        resposta = triplo(n)
        print(f"O triplo de {n} é {resposta}")
    case 3:
        #calcula quadrado
        resposta = quadrado(n)
        print(f"O quadrado de {n} é {resposta}")
    case 4:
        #calcula metade
        resposta = metade(n)
        print(f"A metade de {n} é {resposta}")
    case _:
        print("Opção Invalida!!!!!!!!!!!!!!!")
