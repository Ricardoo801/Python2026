#Supondo que a população de um país A seja da ordem de 80000 habitantes com uma taxa anual de crescimento de 3% e que a população de B seja 200000 habitantes com uma taxa de crescimento de 1.5%.


#Faça um programa que calcule e escreva o número de anos necessários para que a população do país A ultrapasse ou iguale a população do país B, mantidas as taxas de crescimento.

brasil = 80000 
taxa_brasil = (3/100)

espanha = 200000
taxa_espanha = 1.5/100

anos = 0 
while brasil <= espanha:
    anos = anos + 1
    brasil =  brasil + (taxa_brasil * brasil)
    espanha = espanha + (taxa_espanha * espanha)
    
print(brasil)
print(espanha)
print(anos)

