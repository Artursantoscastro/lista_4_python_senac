""" - Entrar com um número e informar se ele é ou não divisível por 5. """
numero = int(input("Digite o numero: "))
if numero % 5==0:
    print(f"O número {numero} é divisivel por 5.")
else: 
    print(f"O número {numero} não é divisivel por 5.")