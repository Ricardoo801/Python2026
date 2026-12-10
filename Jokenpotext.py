print("Jokenpo")


placar1 = 0 
placar2 = 0 
rodada = 0 
while placar1 < 3 and  placar2 < 3 and rodada < 5: 
    rodada += 1 
    jogador1 = input("Pedra, papel, tesoura ? (para J1) ")
    jogador2 = input("Pedra, papel, tesoura ? (para J2) ")

    if jogador1 == "pedra":
        if jogador2 == "papel":
            placar2 += 1 

            print(f"player2 marcou. Placar {placar1} x {placar2}")
        elif jogador2 == "tesoura":
            placar1 += 1 
            print(f"player1 marcou. Placar {placar1} x {placar2}")    
    if jogador1 == "papel":
        if jogador2 == "pedra":
            placar1 += 1 
            print(f"player1 marcou. Placar {placar1} x {placar2}")  
        elif jogador2 == "tesoura":
            placar2 += 1 
            print(f"player2 marcou. Placar {placar1} x {placar2} ")   
    if jogador1 == "tesoura":
        if jogador2 == "papel":
            placar1 +=1 
            print(f"player1 marcou. Placar {placar1} x {placar2} ")  
        elif jogador2 == "pedra":
            placar2 += 1
            print(f"player2 marcou. Placar {placar1} x {placar2} ")          
    elif jogador2 == jogador1:
        print(f"empate na rodada. Placar {placar1} x {placar2} ")

if placar1 ==  placar2:
    print(f"empate na partida. Placar {placar1} x {placar2}")
elif placar1 > placar2:
    print(f"O player1 venceu a partida por {placar1} x {placar2}")
else:
    print(f"O player2 venceu a partida por {placar1} x {placar2}")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    #if placar1 == 3 and placar2 == 0:
        #print("player1 venceu por 3 a 0")
        #break
    #if placar1 == 0 and placar2 == 3:
        #print("player2 venceu por 3 a 0")
        #break 
    #if placar1 == 5:
        #print("o jogador1 venceu a partida")
        #break
    #elif placar2 == 5:
        #print("o jogador2 venceu a partida")  
        #break


    

