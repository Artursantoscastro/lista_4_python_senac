""" Construir um algoritmo que leia dois números e efetue a adição.
Caso o valor somado seja maior que 20, este deverá ser apresentado somando-se
a ele mais 8; Caso o valor somado seja menor ou igual a 20, este deverá ser
apresentado subtraindo-se 5. """
soma = 0
for i in range(2):
    numero = int(input(f"Digite o {i + 1} número: "))
    if numero >=20:
        soma = numero + 8
        print(soma)
    else: 
        numero <=20
        subtracao = numero - 5
        print(subtracao)


