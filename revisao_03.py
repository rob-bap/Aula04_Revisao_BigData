print ('''
CLASSIFICAÇÃO DE IDADE
       
ADULTO: 18 ANOS OU MAIS
ADOLESCENTE: 12 A 17 ANOS
CRIANÇA: 11 ANOS OU MENOS
''')

opcao = float(input("Digite sua idade: "))

match opcao:

    case n if n >= 18:
        print("\nVocê é adulto.")

    case n if 12 <= n <= 17:
        print("\nVocê é adolescente.")

    case n if 0 <= n < 12:
        print("\nVocê é criança")
    
    case _:
        print("\nOpção invalida")

print("\nPrograma encerrado.")