#Faça um programa que leia 5 números e informe o maior número.

numero1 = input("me informe um numero qualquer")
numero2 = input("me informe o segundo numero")
numero3 = input("me informe o terceiro numero")
numero4 = input("me informe o quarto numero")
numero5 = input("me informe o quinto numero")

if (numero1 > numero2) and (numero1 > numero3) and (numero1 > numero4) and (numero1 > numero5):
    print(f"o maior numero dentre todos esses é o {numero1}")


if (numero2 > numero1) and (numero2 > numero3) and (numero2 > numero4) and (numero2 > numero5):
    print(f"o maior dentre esses numeros é o {numero2}")


if (numero3 > numero1) and (numero3 > numero2) and (numero3 > numero4) and (numero3 > numero5):
    print(f"o maior dentre esses numeros é o {numero3}")


if (numero4 > numero1) and (numero4 > numero2) and (numero4 > numero3) and (numero4 > numero5):
    print(f"o maior dentre esses numeros é o {numero4}")


if (numero5 > numero1) and (numero5 > numero2) and (numero5 > numero3) and (numero5 > numero4):
    print(f"o maior dentre esses numeros é o {numero5}")