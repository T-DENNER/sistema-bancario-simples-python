#sistema bancario simples

saldo = 0.0
extrato = []
numero_saques = 0
LIMITE_SAQUES = 3
LIMITE_VALOR_SAQUE = 500.0

def depositar(valor):
    global saldo
    if valor <= 0:
        print("Valor inválido.")
        return
    saldo += valor
    extrato.append(f"Depósito: R$ {valor:.2f}")
    print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")

def sacar(valor):
    global saldo, numero_saques
    if valor <= 0:
        print("Valor inválido.")
        return
    if valor > saldo:
        print("Saldo insuficiente.")
        return
    if valor > LIMITE_VALOR_SAQUE:
        print(f"O valor máximo por saque é R$ {LIMITE_VALOR_SAQUE:.2f}.")
        return
    if numero_saques >= LIMITE_SAQUES:
        print("Você atingiu o limite de saques diários.")
        return

    saldo -= valor
    numero_saques += 1
    extrato.append(f"Saque: R$ {valor:.2f}")
    print(f"Saque de R$ {valor:.2f} realizado com sucesso.")

def ver_extrato():
    print("\n======== Extrato ========")
    if not extrato:
        print("Nenhuma movimentação.")
    else:
        for mov in extrato:
            print(mov)
    print(f"Saldo atual: R$ {saldo:.2f}")
    print(f"Saques realizados: {numero_saques}/{LIMITE_SAQUES}\n")

def menu():
    while True:
        print("======== Sistema Bancário ========")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Extrato")
        print("4 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            valor = float(input("Digite o valor do depósito: "))
            depositar(valor)
        elif opcao == "2":
            valor = float(input("Digite o valor do saque: "))
            sacar(valor)
        elif opcao == "3":
            ver_extrato()
        elif opcao == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
