from app.armazenamento import obter_resumo_armazenamento
from app.cadastro import (
    cadastrar_peca,
    listar_pecas_por_status,
    listar_todas_as_pecas,
    remover_peca,
)
from app.relatorio import gerar_relatorio
from app.utils import (
    exibir_titulo,
    formatar_peca,
    ler_decimal,
    ler_inteiro_positivo,
    ler_opcao_menu,
    ler_texto,
    pausar,
)


def exibir_menu():
    exibir_titulo("SISTEMA DE INSPECAO DE PECAS")
    print("1. Cadastrar nova peca")
    print("2. Listar pecas aprovadas")
    print("3. Listar pecas reprovadas")
    print("4. Remover peca cadastrada")
    print("5. Listar caixas fechadas")
    print("6. Gerar relatorio final")
    print("7. Sair")


def acao_cadastrar_peca(pecas, proximo_id):
    exibir_titulo("CADASTRO DE NOVA PECA")

    peso = ler_decimal("Informe o peso da peca (g): ")
    cor = ler_texto("Informe a cor da peca: ")
    comprimento = ler_decimal("Informe o comprimento da peca (cm): ")

    peca = cadastrar_peca(pecas, proximo_id, peso, cor, comprimento)

    print("\nPeca cadastrada com sucesso.")
    print(f"ID: {peca['id']}")
    print(f"Status: {peca['status']}")

    if peca["status"] == "Reprovada":
        print("Motivos da reprovacao:")
        for motivo in peca["motivos_reprovacao"]:
            print(f"- {motivo}")

    return proximo_id + 1


def exibir_lista_de_pecas(pecas, titulo):
    exibir_titulo(titulo)

    if not pecas:
        print("Nenhuma peca encontrada.")
        return

    for peca in pecas:
        print(formatar_peca(peca))


def acao_remover_peca(pecas):
    exibir_titulo("REMOVER PECA")

    if not pecas:
        print("Nao ha pecas cadastradas para remover.")
        return

    print("Pecas cadastradas:")
    for peca in listar_todas_as_pecas(pecas):
        print(formatar_peca(peca))

    id_peca = ler_inteiro_positivo("\nInforme o ID da peca que deseja remover: ")
    peca_removida = remover_peca(pecas, id_peca)

    if peca_removida is None:
        print("Nenhuma peca encontrada com esse ID.")
        return

    print("Peca removida com sucesso.")
    print(formatar_peca(peca_removida))
    print("As caixas foram recalculadas automaticamente com base nas pecas aprovadas atuais.")


def acao_listar_caixas_fechadas(pecas):
    exibir_titulo("CAIXAS FECHADAS")

    resumo = obter_resumo_armazenamento(pecas)
    caixas_fechadas = resumo["caixas_fechadas"]

    if not caixas_fechadas:
        print("Nenhuma caixa fechada no momento.")
        print(f"Pecas na caixa aberta: {len(resumo['caixa_aberta'])}")
        return

    for caixa in caixas_fechadas:
        ids_das_pecas = ", ".join(str(peca["id"]) for peca in caixa["pecas"])
        print(f"Caixa {caixa['numero']} - 10 pecas")
        print(f"IDs das pecas: {ids_das_pecas}\n")

    print(f"Pecas na caixa aberta: {len(resumo['caixa_aberta'])}")


def acao_gerar_relatorio(pecas):
    exibir_titulo("RELATORIO FINAL")

    dados = gerar_relatorio(pecas)

    print(f"Total de pecas cadastradas: {dados['total_pecas']}")
    print(f"Total de pecas aprovadas: {dados['total_aprovadas']}")
    print(f"Total de pecas reprovadas: {dados['total_reprovadas']}")
    print(f"Quantidade de caixas fechadas: {dados['quantidade_caixas_fechadas']}")
    print(f"Quantidade de pecas na caixa aberta: {dados['pecas_caixa_aberta']}")
    print(f"Percentual de aprovacao: {dados['percentual_aprovacao']:.2f}%")
    print(f"Percentual de reprovacao: {dados['percentual_reprovacao']:.2f}%")


def executar():
    pecas = []
    proximo_id = 1

    while True:
        exibir_menu()
        opcao = ler_opcao_menu()

        if opcao == 1:
            proximo_id = acao_cadastrar_peca(pecas, proximo_id)
            pausar()
        elif opcao == 2:
            aprovadas = listar_pecas_por_status(pecas, "Aprovada")
            exibir_lista_de_pecas(aprovadas, "PECAS APROVADAS")
            pausar()
        elif opcao == 3:
            reprovadas = listar_pecas_por_status(pecas, "Reprovada")
            exibir_lista_de_pecas(reprovadas, "PECAS REPROVADAS")
            pausar()
        elif opcao == 4:
            acao_remover_peca(pecas)
            pausar()
        elif opcao == 5:
            acao_listar_caixas_fechadas(pecas)
            pausar()
        elif opcao == 6:
            acao_gerar_relatorio(pecas)
            pausar()
        elif opcao == 7:
            print("\nEncerrando o sistema. Ate logo!")
            break
        else:
            # Qualquer valor fora do intervalo do menu e tratado aqui.
            print("Opcao invalida. Escolha um numero entre 1 e 7.")
            pausar()
