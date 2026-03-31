import os
import time
os.system("cls")

usuario_senha = ("Luis123", "123456")

while True:
    usuario = str(input("Digite o usuario: ")) 
    senha = str(input("Digite a senha: "))
    
    if (usuario, senha) == usuario_senha:
        print("Acesso liberado!")
        break
    else:
        print("Tente Novamente... \n")