VH = float(input("quanto você ganha por hora? R$"))
HR = int(input("quantas horas você trabalha por mês? R$"))
Salário_bruto = VH * HR
print(f"o salário bruto no mês é de R${Salário_bruto}")


desconto = 11 /100
impostos_de_renda = desconto * Salário_bruto
print(f"o desconto que irá ter nos impostos de renda será de R${impostos_de_renda}")

Desconto_INSS = 8 /100
INSS = Desconto_INSS * Salário_bruto
print(f"o desconto do INSS será de R${INSS}")

Desconto_Sindicato = 5 / 100
Sindicato = Desconto_Sindicato * Salário_bruto
print(f"o desconto do sindicato será de R${Sindicato}")



Salário_líquido = Salário_bruto - (impostos_de_renda + INSS + Sindicato)
print(f"o salário líquido será de R${Salário_líquido}")

print("----------------------------------------------------------------------------")

print(f"+ Salário Bruto : R${Salário_bruto}")
print(f"- IR (11%) : R${impostos_de_renda}")
print(f"- INSS (-8%) : R${INSS}")
print(f"- Sindicato ( 5%) : R${Sindicato}")
print(f"= Salário Liquido : R${Salário_líquido}")
