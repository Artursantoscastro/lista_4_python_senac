""" - Entrar com um número e informar se ele é divisível por 3 e por 7. """
numero = int(input("Digite o número: "))
if numero %3==0 and numero %7==0:
    print(f"O número {numero} é divisivel por 3 e por 7. ")
else:
    print(f"O número {numero} não é divisivel por nenhum dos números. ")