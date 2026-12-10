#programa da loja de tintas

area_deve_ser_pintada = float(input("informe o tamanho da área a ser pintada em metros quadrados:  " ))


cobertura_tinta = area_deve_ser_pintada / 3 
lata_de_tinta = float(cobertura_tinta / 18)
preço = lata_de_tinta * 80 

if lata_de_tinta == float(lata_de_tinta):
    lata_de_tinta = int(lata_de_tinta)
    
    print(f"A quantidade de latas de tinta será de {lata_de_tinta}")
print(f"O preço será de R${preço}")