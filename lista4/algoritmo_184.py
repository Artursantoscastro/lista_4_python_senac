""" Entrar com 8 números e , para cada número, imprimir o logaritmo
desse número na base 10. """
import math
for i in range(8):
    numeros = int(input(f"Digite o {i + 1} numero: "))
    logaritmo_base10 = math.log10(numeros)
    print(logaritmo_base10) 