
for numero in range(4):
    numero = int(input("Digite qualquer numero inteiro "))
    if numero<0 or numero > 10:
        print("número inválido")
    else:
        print(f"o número {numero} digitado é válido")

 #-------------------------------------------------------------------------------------
 
#Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual ao nome do usuário, mostrando uma mensagem de erro e voltando a pedir as informações

usuario = input("me informe o seu nome de usuário:  ")          #oioioiooi
senha = input("me informe a sua senha: ")

while usuario == senha:
    print("o nome de usuário e senha são  iguais, repita o precesso")
    usuario = input("me informe o seu nome de usuário:  ")
    senha = input("me informe a sua senha: ")   
print("o usuário e a senha derem certo")          