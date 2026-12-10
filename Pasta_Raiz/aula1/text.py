nome = "ricardo"
idade = 15
cidade = "Campo Grande"
estudando = True 

print(type(nome))
print(type(idade))
print(type(cidade))
print(type(estudando))
#----------------------------------------

idade = 15
print(idade)
idade = idade * 2 

print(idade)
#---------------------------------------------------


nome = input("qual o seu nome?")
print (nome)
#--------------------------------------------------

idade = int(input("qual sua idade ?"))
nome = input("qual seu nome?")   
if idade >= 18: 
    print("pode dirigir")
else:
    print("não pode dirigir") 
 
print(nome)



for ricardo in range(5):
    print()


for -> palavra reservada do python para repeticao
i   -> nome da varivel que vai ser utilizada dentro do bloco do for
in  -  palavra reservada que indica onde o for vai ser executado.
range(5) -> palavra reservarada que indica como vai ser a exeucutado a iteracao.

Tudo que tiver dentro do bloco do for vai ser repetido a quantidade de vezes que estiver indicado.





#-------------------------------------------------

#Estrutura de repetição for

exemplo: 

numero = int(input(informe um numero"))
for i in range (5):
    multiplicador = i + 1
    resultado = numero * multiplicador 
    print(f"{numero} x {multtiplicador} = {resulattado}")




# ou seja, o numero vai ser multiplicado por 1,2,3,4,5 
a partir da quantidade de vezes que o (for) for executado dentro do bloco range.

ja a estrutura de repetição while é usada quando não sabemos a quantidade de vezes que formos executar o codigo.

exemplo:

while true :
    int(input("informe um numero"))
    if numero >=1 ou numero <=10:
    print("o numero será válido")
    else:
        print("o numero não será válido")

#ou seja o sistema irá fcar pedinddo um numero até ele dar um numero valido para o sitema.







 