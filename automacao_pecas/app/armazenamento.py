CAPACIDADE_CAIXA = 10


def obter_pecas_aprovadas(pecas):
    return [peca for peca in pecas if peca["status"] == "Aprovada"]


def organizar_caixas(pecas_aprovadas):
    caixas_fechadas = []
    caixa_aberta = []

    for peca in pecas_aprovadas:
        caixa_aberta.append(peca)

        if len(caixa_aberta) == CAPACIDADE_CAIXA:
            # A caixa e copiada antes de limpar a lista para manter o agrupamento fechado.
            caixas_fechadas.append(
                {
                    "numero": len(caixas_fechadas) + 1,
                    "pecas": list(caixa_aberta),
                }
            )
            caixa_aberta.clear()

    return caixas_fechadas, caixa_aberta


def obter_resumo_armazenamento(pecas):
    # O armazenamento e sempre recalculado a partir das pecas aprovadas atuais.
    pecas_aprovadas = obter_pecas_aprovadas(pecas)
    caixas_fechadas, caixa_aberta = organizar_caixas(pecas_aprovadas)

    return {
        "pecas_aprovadas": pecas_aprovadas,
        "caixas_fechadas": caixas_fechadas,
        "caixa_aberta": caixa_aberta,
    }
