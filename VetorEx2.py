import os
import time
os.system("cls")

arraynum = []
quantidade_num = 5

print("Números negativos serão igualados a 0.")
print()

for i in range(quantidade_num):
    num = int(input(f"Digite o {i+1}ª número: "))
    
    if num <0:
        arraynum.append(0)
    else:
        arraynum.append(num)
    
print(f"Lista dos valores: {arraynum}")

