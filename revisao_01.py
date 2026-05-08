print ('''
[1] - CRIANÇA
[2] - ADOLESCENTE
[3] - ADULTO
''')

opcao = int(input("Digite uma opção: "))

match opcao:

    case 1:
        print("Você é criança.")

    case 2:
        print("Você é adolescente.")

    case 3:
        print("Você é adulto")
    
    case _:
        print("Opção invalida")

print("Programa encerrado.")