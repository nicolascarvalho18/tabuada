def mostrar_tabuada(numero):
    """Exibe a tabuada de um número específico."""
    print("=" * 30)
    print(f"        Tabuada do {numero}")
    print("=" * 30)
    for i in range(1, 11):
        print(f"{numero:2} x {i:2} = {numero * i:3}")
    print("=" * 30)


def mostrar_todas_tabuadas():
    """Exibe todas as tabuadas de 1 a 10."""
    for numero in range(1, 11):
        mostrar_tabuada(numero)


def menu():
    """Menu principal do programa."""
    while True:
        print("\n===== MENU TABUADA =====")
        print("1 - Ver tabuada de um número")
        print("2 - Ver todas as tabuadas (1 a 10)")
        print("3 - Sair")
        print("=========================")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            try:
                numero = int(input("Digite o número da tabuada: "))
                mostrar_tabuada(numero)
            except ValueError:
                print("Por favor, digite um número válido.")
        elif opcao == '2':
            mostrar_todas_tabuadas()
        elif opcao == '3':
            print("Saindo do programa... Até logo! 👋")
            break
        else:
            print("Opção inválida! Tente novamente.")



if __name__ == "__main__":
    menu()
