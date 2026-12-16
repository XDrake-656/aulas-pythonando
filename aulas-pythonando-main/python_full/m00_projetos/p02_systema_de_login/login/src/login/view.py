from time import sleep

from controler import ControllerLogin, ControllerSingUp, colors, read_int, table, title

while True:
    table(["criar conta", "logar no sistema", "sair do sistema"])
    opt = read_int(f"{colors(2)}Sua opção: {colors()}")
    if opt == 1:
        title(" NOVO CADASTRO ")
        name = input("digite seu nome: ")
        email = input("digite seu email: ")
        password = input("digite sua senha: ")
        result = ControllerSingUp.sing_up(name, email, password)

        if result == 2:
            print(f"{colors(1)}Nome invalido{colors()}")
        elif result == 3:
            print(f"{colors(1)}Email invalido{colors()}")
        elif result == 4:
            print(f"{colors(1)}Senha invalido{colors()}")
        elif result == 5:
            print(f"{colors(1)}Email ja cadastrado{colors()}")
        elif result == 6:
            print(f"{colors(1)}Erro interno do sistema{colors()}")
        elif result == 1:
            print(f"{colors(2)}Usuario cadastrado com sucesso{colors()}")

    elif opt == 2:
        title(" LOGAR NO SISTEMA ")
        email = input("digite seu email: ")
        password = input("digite sua senha: ")
        result = ControllerLogin.login(email, password)

        if not result:
            print(f"{colors(1)}Email ou senha invalidos!{colors()}")
        else:
            print(result)

    elif opt == 3:
        print(" ENCERRANDO SISTEMA... ")
        break
    
    else:
        print(f"{colors(1)}ERRO! Opção não valida.{colors()}")
        sleep(1)
