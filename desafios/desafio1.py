# difinindo a fatorial de algum número... 

numero = int(input("me informe um numero qualquer: ")) 
resultado = 1   
for i in range(numero):
    multiplicador = i + 1 
    print(f" {multiplicador} ", end = "")
    if multiplicador < numero: 
        print(f"x", end= "") 
    resultado = multiplicador * resultado 
print(f" = {resultado}")
    
    
    