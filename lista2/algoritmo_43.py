""" – Entrar com um número e imprimir o logaritmo desse número na
base 10. """
import math

# Entrada do número
numero = float(input("Digite um número: "))

# Verificação: logaritmo só é definido para números positivos
if numero > 0:
    log_base10 = math.log10(numero)
    print(f"\nO logaritmo de {numero} na base 10 é: {log_base10:.6f}")
else:
    print("\nErro: o logaritmo só é definido para números positivos.")
