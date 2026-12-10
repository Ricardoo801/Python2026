tanque = 50 
trecho_percorrido_total  = 0 
consumo_medio = 12 
usuario_cancelou = False
while tanque > 0 and not usuario_cancelou:
    trecho_percorrido = float(input("Quantos km foram percorridos?"))  
    if trecho_percorrido == 0:
        usuario_cancelou = True
    else:
        combustivel_consumido =  trecho_percorrido/consumo_medio  
        tanque -= combustivel_consumido
        trecho_percorrido_total += trecho_percorrido 

        if tanque < 10 and  tanque > 0: 
            print("ALERTA!! O carro entrou na reserva! Procure um posto para reabastecer")
        print("finalizou o laço")
print(f" A distância total percorrida foi de {trecho_percorrido_total}km sobrando {tanque}litros")  
  
