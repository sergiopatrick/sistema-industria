PESO_MINIMO = 95
PESO_MAXIMO = 105
COMPRIMENTO_MINIMO = 10
COMPRIMENTO_MAXIMO = 20
CORES_PERMITIDAS = {"azul", "verde"}


def normalizar_cor(cor):
    return cor.strip().lower()


def validar_peso(peso):
    return PESO_MINIMO <= peso <= PESO_MAXIMO


def validar_cor(cor):
    return normalizar_cor(cor) in CORES_PERMITIDAS


def validar_comprimento(comprimento):
    return COMPRIMENTO_MINIMO <= comprimento <= COMPRIMENTO_MAXIMO


def avaliar_peca(peso, cor, comprimento):
    motivos_reprovacao = []

    if not validar_peso(peso):
        motivos_reprovacao.append("peso fora do intervalo permitido")

    if not validar_cor(cor):
        motivos_reprovacao.append("cor nao permitida")

    if not validar_comprimento(comprimento):
        motivos_reprovacao.append("comprimento fora do intervalo permitido")

    status = "Aprovada" if not motivos_reprovacao else "Reprovada"

    return {
        "status": status,
        "motivos_reprovacao": motivos_reprovacao,
        "cor_normalizada": normalizar_cor(cor).capitalize(),
    }
