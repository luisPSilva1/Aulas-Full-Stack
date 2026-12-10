usuario = (input("Digite o seu nome de usuário: ")).lower()
senha = (input("Digite sua senha: ")).lower()
perfil = (input("Digite seu usuário: ")).lower()

if usuario == "sistema" and senha == "abc123" and perfil == "admin":
    print(f"Usuário: {usuario}")
    print(f"Senha: {senha}")
    print(f"perfil (Admin/funcionário): {perfil}")
    print("Acesso autorizado!")
    print(f"Perfil: {perfil}")

elif usuario == "sistema" and senha == "abc123" and perfil == "funcionario":
    print(f"Usuário: {usuario}")
    print(f"Senha: {senha}")
    print(f"perfil (Admin/funcionário): {perfil}")
    print("Acesso autorizado!")
    print(f"Perfil: {perfil}")
else:
    print("Acesso negado!")