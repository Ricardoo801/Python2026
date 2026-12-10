# 1. Criando uma lista com valores iniciais ou vazia
notas = [8.5, 7.0, 9.0]
vazia = []

# 2. Acessando e alterando valores pelo índice (começa em 0)
print(notas[0])          # Mostra 8.5 (primeira gaveta)
notas[1] = 7.5           # Troca o 7.0 por 7.5

# 3. Adicionando um item no final usando soma de listas (+)
notas = notas + [10.0]   # Agora notas é [8.5, 7.5, 9.0, 10.0]

# 4. Descobrindo o tamanho com len() e percorrendo com for
tamanho = len(notas)     # Resultado: 4
for i in range(tamanho):
    print("Gaveta", i, "tem o valor:", notas[i])

# 5 Utilizando foreach (for in) para percorrer a lista. Aqui somente os valores são mostrados, sem o índice.
for nota in notas:
    print("Nota:", nota)    
