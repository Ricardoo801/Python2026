quantidade_pescada = float(input("informe a quantidade da pesca em kilos"))
excedente = quantidade_pescada - 50 
if excedente>0:
    multa = excedente * 4
    print(f"o valor da multa será{multa}")
    print("o pescador deverá pagar uma multa")
    
else:
     print("o pescador não será multado")
