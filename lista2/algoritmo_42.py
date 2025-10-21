""" – Entrar com um ângulo em graus e imprimir: seno, co-seno,
tangente, secante, co-secante e co-tangente deste ângulo. Use o módulo math. """
import math

# Entrada do ângulo em graus
angulo_graus = float(input("Digite o ângulo em graus: "))

# Conversão para radianos (necessário para usar funções trigonométricas do math)
angulo_radianos = math.radians(angulo_graus)

# Cálculos
seno = math.sin(angulo_radianos)
cosseno = math.cos(angulo_radianos)
tangente = math.tan(angulo_radianos)

# Evitar divisões por zero
if cosseno != 0:
    secante = 1 / cosseno
else:
    secante = float('inf')

if seno != 0:
    cossecante = 1 / seno
else:
    cossecante = float('inf')

if tangente != 0:
    cotangente = 1 / tangente
else:
    cotangente = float('inf')

# Saída formatada
print(f"\nÂngulo: {angulo_graus}°")
print(f"Seno: {seno:.6f}")
print(f"Cosseno: {cosseno:.6f}")
print(f"Tangente: {tangente:.6f}")
print(f"Secante: {secante:.6f}")
print(f"Cossecante: {cossecante:.6f}")
print(f"Cotangente: {cotangente:.6f}")
