grade_linha = int(input("informe a grade da tabuada"))
for linha in range(grade_linha):

    for coluna in range(grade_linha):
        tabuada = (linha + 1) * (coluna + 1)
        #primeira execução do for de dentro :
        #  linha está valor 0
        #  coluna está com valor 0
        #  execução da linha 3 -> tabuada  = (0 + 1) * (0 + 1) - >tabuada 1
        #  na linha do print tabuada imprime valor 1 e por conta do end fica na mesma linha
        #segunda execução do for de dentro:
        #  linha está com valor 0
        #  coluna está com valor 1
        #  execução da linha 3 -> tabuada  = (0 + 1) * (1 + 1) - >tabuada 2
        # na linha do print tabuada imprime valor 2 e por conta do end fica na mesma linha
        #um_espaco=" "
        #dois_espacos="  "
        #if tabuada < 10:
        #    print(f"{tabuada}{dois_espacos}", end="")
        #else:
        #   print(f"{tabuada}{um_espaco}", end="")
        if tabuada < 10:
            espaco = "  "
        else:
            espaco = " "
        print(f"{tabuada}{espaco}", end= "")       
    print("") 