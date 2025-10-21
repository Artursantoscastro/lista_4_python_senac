""" - Entrar com um número e imprimir a raiz quadrada do número caso
ele seja positivo e o quadrado do número caso ele seja negativo. """
import math
numero = int(input("Digite o numero: "))
if numero >=0: 
    raiz_quadrada = math.sqrt(numero)
    print(f"A raiz quadrada do {numero} é: {raiz_quadrada}")
else:
    quadrado = numero**2
    print(f"O quadrado do {numero} é: {quadrado}")