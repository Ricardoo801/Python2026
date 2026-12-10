#Eleições--peça para o usuário a quantidade de votadores. E peça para cada um deles votar. Onde irão ter 3 candidatos: Lula, Renan e Flávio. Mostre o resultado dos votos e mostre quantos votos cada candidato ficou.
num_eleitores = int(input("quantos eleitores existem nesta votação?"))

candidato_lula = 0 
candidato_bolsonaro = 0 
candidato_renan = 0 
for voto in range(num_eleitores):
        voto = input("em qual candidato você irá votar?") 
        if voto == "Bolsonaro":
            candidato_bolsonaro += 1 
        if voto ==  "Lula":
            candidato_lula += 1 
        if voto == "Renan":
            candidato_renan += 1 

Resultado = print("Os votos de cada candidato foi:")
print(f"Renan recebeu total de votos {candidato_renan}")
print(f"Lula recebeu total de votos {candidato_lula}")
print(f"Bolsonaro recebeu total de votos {candidato_bolsonaro}")



if candidato_bolsonaro > candidato_lula and candidato_bolsonaro > candidato_renan:
    print(f"o candidato vencedor da eleição foi Bolsonaro")

if candidato_renan > candidato_bolsonaro and candidato_renan > candidato_lula:
    print(f"o candidato vencedor da eleição foi Renan")
if candidato_lula > candidato_renan and candidato_lula > candidato_bolsonaro:
    print(f"o candidato vencedor foi Lula")




     




    

