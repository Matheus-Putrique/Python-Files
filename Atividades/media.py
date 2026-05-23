nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 6:
    print(f"{media:.2f} Aprovado")
elif media <= 5.9 and media >= 1:
    print(f"{media:.2f} Recuperação")
else:
    print(f"{media:.2f} Reprovado")