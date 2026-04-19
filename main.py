
saldo = 1000.0

historico = []


def mostrar_menu():
    print("\n--- MENU ---")
    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")


def depositar(saldo, valor, historico):
    if valor <= 0:
        print("Valor inválido para depósito!")
    else:
        saldo += valor
        historico.append(f"Depósito: +R${valor}")
        print("Depósito realizado com sucesso!")
        print(f"Saldo atual: R${saldo}")
    return saldo


def sacar(saldo, valor, historico):
    if valor <= 0:
        print("Valor inválido para saque!")
    elif valor > saldo:
        print("Saldo insuficiente!")
    else:
        saldo -= valor
        historico.append(f"Saque: -R${valor}")
        print("Saque realizado com sucesso!")
        print(f"Saldo atual: R${saldo}")
    return saldo



while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"Seu saldo atual é: R${saldo}")

    elif opcao == "2":
        try:
            valor = float(input("Digite o valor para depositar: "))
            saldo = depositar(saldo, valor, historico)
        except:
            print("Digite um valor numérico válido!")

    elif opcao == "3":
        try:
            valor = float(input("Digite o valor para sacar: "))
            saldo = sacar(saldo, valor, historico)
        except:
            print("Digite um valor numérico válido!")

    elif opcao == "4":
        print("Encerrando o sistema...")
        print("\nHistórico de operações:")
        for item in historico:
            print(item)
        break

    else:
        print("Opção inválida!")