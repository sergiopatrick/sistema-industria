from app.validacao import avaliar_peca


def cadastrar_peca(pecas, proximo_id, peso, cor, comprimento):
    resultado_validacao = avaliar_peca(peso, cor, comprimento)

    # A peca ja e registrada com o status definido pela validacao.
    peca = {
        "id": proximo_id,
        "peso": peso,
        "cor": resultado_validacao["cor_normalizada"],
        "comprimento": comprimento,
        "status": resultado_validacao["status"],
        "motivos_reprovacao": resultado_validacao["motivos_reprovacao"],
    }

    pecas.append(peca)
    return peca


def listar_pecas_por_status(pecas, status):
    return [peca for peca in pecas if peca["status"] == status]


def listar_todas_as_pecas(pecas):
    return list(pecas)


def buscar_indice_por_id(pecas, id_peca):
    for indice, peca in enumerate(pecas):
        if peca["id"] == id_peca:
            return indice

    return None


def remover_peca(pecas, id_peca):
    indice = buscar_indice_por_id(pecas, id_peca)

    if indice is None:
        return None

    return pecas.pop(indice)
