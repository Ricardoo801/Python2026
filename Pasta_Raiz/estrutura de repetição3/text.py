#Supondo que a população de um país A seja da ordem de 80000 habitantes com uma taxa anual de crescimento de 3% e que a população de B seja 200000 habitantes com uma taxa de crescimento de 1.5%.


#Faça um programa que calcule e escreva o número de anos necessários para que a população do país A ultrapasse ou iguale a população do país B, mantidas as taxas de crescimento.


continuar = True
while continuar:
    brasil = float(input("informe a quantidade da populção do Brasil:  ")) 
    taxa_brasil = float(input("informe a taxa de crescimento:  "))
    taxa_brasil = taxa_brasil/100

    espanha = float(input("informe a quantidade da populção da Espanha:  "))
    taxa_espanha = float(input("informe a taxa de crescimento:  "))
    taxa_espanha = taxa_espanha/100

    anos = 0 
    while brasil <= espanha:
        anos = anos + 1
        brasil =  brasil + (taxa_brasil * brasil)
        espanha = espanha + (taxa_espanha * espanha)
    
    print(brasil)
    print(espanha)
    print(anos)
    continuar = input("deseja continuar?  ")
    if continuar != "sim":
        continuar = False
    