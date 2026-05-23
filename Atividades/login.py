login_correto = "Admin"
senha_correta = 1234

login = str(input("Usuario: "))
senha = int(input("Senha: "))

if login == login_correto and senha == senha_correta:
    print("Login Realizado")
else:
    print("Senha ou Usuario incorreto")