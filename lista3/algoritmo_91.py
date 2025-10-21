""" Construir um algoritmo que leia dois valores numéricos inteiros e
efetue a adição; caso o resultado seja maior que 10, apresentá-lo. """
soma = 0
for i in range(2):
    numero = int(input(f"Digite o {i + 1} número: "))
    soma = soma + numero 
    print(soma)