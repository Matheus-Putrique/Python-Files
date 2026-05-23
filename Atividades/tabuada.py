resultado = 0
multiplicador = 1
multiplicado = int(input("Digite a tabuada que deseja saber: "))

while(multiplicador <= 10):
    resultado = multiplicado * multiplicador
    print(f"{multiplicado} x {multiplicador} = {resultado}")
    multiplicador += 1