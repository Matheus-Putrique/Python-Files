print("1- Ver saldo")
print("2- Depositar")
print("3- Sair")
escolha = 0
saldo = float(200.00)
depositar = float(0)

while escolha != 3:
    
    escolha = int(input("Escolha o que você deseja: "))
    
    if escolha == 1 :
        print(f"Seu saldo: {saldo:.2f}")
        
    elif escolha == 2 :
        depositar = float(input("Quanto deseja depositar: "))
        saldo += depositar
        print(f"Deposito feito!")
        
    elif escolha == 3 :
        print("Saindo do programa....")
    else:
        print("Número inválido")
    

