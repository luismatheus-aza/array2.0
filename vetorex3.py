import os
import time
os.system("cls")

preco_total = 0
arrayprecos = []
arraypratos = []

while True:
    
    print("MENU")
    print("""
          =========== MENU ===========
          Código    Prato    Preço
          1        Picanha   R$25,00
          2        Lasanha   R$20,00
          3        Strog     R$18,00
          4        B.Acebo   R$15,00
          5        Pão.Ovo   R%5,00
          """)
    
    codigo = str(input("Digite de 1-5: "))
    
    match codigo:
        case "1":
            preco_total += 25
            arrayprecos.append("R$25.00")
            arraypratos.append("Picanha")
            print("Você escolheu Picanha!")
            print()
        case "2":
            preco_total += 20
            arraypratos.append("Lasanha")
            arrayprecos.append("R$20.00")
            print("Você escolheu Lasanha!")
            print()
        case "3":
            preco_total += 18
            arraypratos.append("Strogonoff")
            arrayprecos.append("R$18.00")
            print("Você escolheu Strogonoff!")
            print()
        case "4":
            preco_total += 15
            arraypratos.append("Bife Acebolado")
            arrayprecos.append("R$15.00")
            print("Você escolheu Bife Acebolado!")
            print()
        case "5":
            preco_total += 5
            arraypratos.append("Pão.Ovo")
            arrayprecos.append("R$5.00")
            print("Você escolheu Pão com Ovo!")
            print()
        case _:
            print("Digite apenas de 1-5")
            print("Tente Novamente... \n")
            
    
    escolha = str(input("Você deseja mais alguma coisa? (S/N): ")).upper()
    
    if escolha != "S":
        print("Obrigado, volte sempre!")
        print()
        break

print(f"--- Prato/s escolhido/s: {arraypratos} ---")
print(f"--- Preço/s: {arrayprecos} ---")
print(f"--- Preço total: R${preco_total} ---")
