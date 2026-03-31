import os
import time
os.system("cls")

arraynum = []
arraypositive = []
num_negativo = 0
quantidade_num = 5

for i in range(quantidade_num):
    num = int(input(f"Digite o {i+1}ª número: "))
    arraynum.append(num)
    
for negative_num in arraynum:
    if negative_num < 0:
        num_negativo += 1
        print(f"Quantidade de números negativos: {num_negativo}")
        
for positive_num in arraynum:
    if positive_num > 0:
        arraypositive.append(positive_num)
        somapositive = sum(arraypositive)

print(f"Soma dos números positivos: {somapositive}")