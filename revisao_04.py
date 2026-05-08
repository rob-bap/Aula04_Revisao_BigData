valor = float(input("Digite o valor: "))

print('''
FORMAS DE PAGAMENTO:
      
1 - PIX (12% desconto)
2 - DÉBITO (8% de desconto)
3 - CRÉDITO (5% de desconto)
4 - DINHEIRO (15% de desconto)    
''')

opcao = int(input("\nDigite a forma de pagamento: "))
desconto = 0
# operacao = True
# if opcao in [1, 2, 3, 4]:

match opcao:

    case 1:
        print("\n-----Pagemento em PIX-----")
        desconto = valor * 0.12
    
    case 2:
        print("\n-----Pagemento em DÉBITO-----")
        desconto = valor * 0.08
    
    case 3:
        print("\n-----Pagemento em CRÉDITO-----")
        desconto = valor * 0.05
    
    case 4:
        print("\n-----Pagemento em DINHEIRO-----")
        desconto = valor * 0.15
    
    case _:
        # operacao = False
        print("\nOpção Inválida")

if desconto != 0:
# if operacao = True:
    valor_final = valor - desconto
    print(f"Preço incial: R${valor:.2F}")
    print(f"Valor do desconto: R${desconto:.2F}")
    print(f"Total a pagar: R${valor_final:.2F}")

else:
    print("Digite uma opção válida.")