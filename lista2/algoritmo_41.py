"""Entrar com quatro números e imprimir a média ponderada ,
sabendo-se que os pesos são respectivamente: 1, 2, 3 e 4 """
numero1 = int(input("Digite o primeiro numero: "))
numero2 = int(input("Digite o segundo numero: "))
numero3 = int(input("Digite o terceiro numero: "))
numero4 = int(input("Digite o quarto numero: "))
peso1 = 1 
peso2 = 2
peso3 = 3
peso4 = 4
soma_dos_produtos = (numero1 * peso1) + (numero2 * peso2) + (numero3 * peso3) + (numero4 * peso4) 
soma_dos_pesos = peso1 + peso2 + peso3 + peso4 
media_ponderada = soma_dos_produtos / soma_dos_pesos
print(f"A medía ponderada é: {media_ponderada}")