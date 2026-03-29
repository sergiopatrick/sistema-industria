def exibir_titulo(texto):
    linha = "=" * 30
    print(f"\n{linha}")
    print(f" {texto}")
    print(linha)


def ler_opcao_menu():
    while True:
        entrada = input("Escolha uma opcao: ").strip()

        if entrada.isdigit():
            return int(entrada)

        print("Opcao invalida. Digite um numero do menu.")


def ler_inteiro_positivo(mensagem):
    while True:
        entrada = input(mensagem).strip()

        if entrada.isdigit() and int(entrada) > 0:
            return int(entrada)

        print("Valor invalido. Digite um numero inteiro positivo.")


def ler_decimal(mensagem):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")

        try:
            return float(entrada)
        except ValueError:
            print("Valor invalido. Digite um numero valido.")


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Entrada vazia. Tente novamente.")


def pausar():
    input("\nPressione Enter para continuar...")


def formatar_peca(peca):
    detalhes = (
        f"ID: {peca['id']} | "
        f"Peso: {peca['peso']:.2f}g | "
        f"Cor: {peca['cor']} | "
        f"Comprimento: {peca['comprimento']:.2f}cm | "
        f"Status: {peca['status']}"
    )

    motivos = peca.get("motivos_reprovacao", [])
    if motivos:
        detalhes += f" | Motivos: {', '.join(motivos)}"

    return detalhes
