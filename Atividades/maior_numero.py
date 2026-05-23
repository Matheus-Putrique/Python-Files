num1 = input("Primeiro numero: ")
num2 = input("Segundo numero: ")
num3 = input("Terceiro numero: ")

if num1 > num2 and num1 > num3:
    print(f"{num1} é maior que {num2} e {num3}")
elif num2 > num1 and num2 > num3:
    print(f"{num2} é maior que {num1} e {num3}")
else:
    print(f"{num3} é maior que {num1} e {num2}")