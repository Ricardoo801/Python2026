deposito_inicial = float(input("informe qual será o valor inicial: "))
aporte_mensal = float(input("defina o valor do aporte mensal: "))
taxa_juros = float(input("qual taxa de juros: "))
meta = int(input("qual a sua meta"))
montante = deposito_inicial
contador_meses = 0
while montante < meta:
    montante = montante + aporte_mensal
    juros_montante = montante * taxa_juros/100 
    montante = juros_montante + montante
    contador_meses += 1 

contador_anos = int(contador_meses/12) 

print(f"a meta do valor proposto foi atingida em {contador_meses} meses que equivalem à {contador_anos} anos, com o valor total de R${montante:.2f}")
 

     