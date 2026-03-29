from app.armazenamento import obter_resumo_armazenamento
from app.cadastro import listar_pecas_por_status


def gerar_relatorio(pecas):
    total_pecas = len(pecas)
    pecas_aprovadas = listar_pecas_por_status(pecas, "Aprovada")
    pecas_reprovadas = listar_pecas_por_status(pecas, "Reprovada")
    resumo_armazenamento = obter_resumo_armazenamento(pecas)

    total_aprovadas = len(pecas_aprovadas)
    total_reprovadas = len(pecas_reprovadas)

    percentual_aprovacao = 0
    percentual_reprovacao = 0

    if total_pecas > 0:
        percentual_aprovacao = (total_aprovadas / total_pecas) * 100
        percentual_reprovacao = (total_reprovadas / total_pecas) * 100

    return {
        "total_pecas": total_pecas,
        "total_aprovadas": total_aprovadas,
        "total_reprovadas": total_reprovadas,
        "quantidade_caixas_fechadas": len(resumo_armazenamento["caixas_fechadas"]),
        "pecas_caixa_aberta": len(resumo_armazenamento["caixa_aberta"]),
        "percentual_aprovacao": percentual_aprovacao,
        "percentual_reprovacao": percentual_reprovacao,
    }
