# #5. Encontre o Maior Valor

# * Objetivo: Descobrir o maior número em um loop de 5 iterações sem usar listas.
# * Entrada Exemplo (valores passados um a um no loop): 14, 35, 8, 21, 4
# * Saída Exemplo: O maior valor encontrado foi: 35  

quantidadade_numeros = 5 
numero_maior = 0 
for i in range(quantidadade_numeros):
    num = int(input("informe um número")) 
    if num > numero_maior:
        numero_maior = num 
print(f"o número maior foi o {numero_maior}")        
        
quantidadade_numeros = 5 
numero_maior = 0 
for i in range(quantidadade_numeros):
    num = int(input("informe um número: ")) 
    if num > numero_maior:
        numero_maior = num

print(f"O maior número informado foi: {numero_maior}")

# Interacao 0
# i = 0
# na linha 4 -> pergunta um número para o usuario -> digamos usuario digitou 10 -> num = 10
# na linha 5 e 6 -> if num > numero_maior: -> if 10 > 0: -> True -> numero_maior = 10
# 
# Interacao 1
# i = 1
# na linha 4 -> pergunta um número para o usuario -> digamos usuario digitou 5 -> num = 5
# na linha 5 e 6 -> if num > numero_maior: -> if 5 > 10: -> False -> não entra no if
# 
# Interacao 2
# i = 2
# na linha 4 -> pergunta um número para o usuario -> digamos usuario digitou 20 -> num = 20
# na linha 5 e 6 -> if num > numero_maior: -> if 20 > 10: -> True -> numero_maior = 20
# 
# Interação 3 
# i = 3
# na linha 4 -> pergunta um número para o usuario -> digamos usuario digitou 15 -> num = 15
# na linha 5 e 6 -> if num > numero_maior: -> if 15 > 20: -> False -> não entra no if
# 
# Interacao 4
# i = 4
# na linha 4 -> pergunta um número para o usuario -> digamos usuario digitou 5 -> num = 5
# na linha 5 e 6 -> if num > numero_maior: -> if 5 > 20: -> False -> não entra no if
# difinindo a fatorial de algum número... 


