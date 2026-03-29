# Sistema de Automacao de Pecas

## Descricao do projeto

Este projeto simula um sistema de automacao industrial para inspecao de pecas em uma linha de montagem. O programa substitui a avaliacao manual por regras automaticas de qualidade, classifica as pecas em aprovadas ou reprovadas, organiza as pecas aprovadas em caixas e gera um relatorio final de produtividade.

O sistema foi desenvolvido em Python 3 com foco didatico, priorizando logica de programacao, funcoes, condicionais, repeticao e modularizacao.

## Objetivo

Automatizar a inspeccao de pecas com base em tres criterios:

- Peso entre 95g e 105g
- Cor permitida: Azul ou Verde
- Comprimento entre 10cm e 20cm

Ao final, o sistema permite acompanhar a producao, verificar caixas fechadas e analisar o percentual de aprovacao e reprovacao.

## Funcionalidades

- Cadastrar nova peca com ID automatico
- Validar peso, cor e comprimento
- Classificar pecas como aprovadas ou reprovadas
- Listar pecas aprovadas
- Listar pecas reprovadas
- Remover peca cadastrada com seguranca
- Recalcular as caixas com base nas pecas aprovadas atuais
- Listar caixas fechadas
- Gerar relatorio final de produtividade
- Validar entradas do usuario para evitar erros no terminal

## Estrutura de pastas

```text
automacao_pecas/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── app/
│   ├── __init__.py
│   ├── menu.py
│   ├── cadastro.py
│   ├── validacao.py
│   ├── armazenamento.py
│   ├── relatorio.py
│   └── utils.py
│
└── data/
    └── .gitkeep
```

## Arquitetura do sistema

O projeto foi dividido em modulos pequenos, cada um com uma responsabilidade clara:

- `main.py`: inicia a aplicacao
- `app/menu.py`: controla o menu principal e o fluxo de execucao
- `app/cadastro.py`: cadastra, lista e remove pecas
- `app/validacao.py`: aplica as regras de qualidade
- `app/armazenamento.py`: organiza pecas aprovadas em caixas
- `app/relatorio.py`: monta os indicadores finais
- `app/utils.py`: centraliza leitura segura e funcoes auxiliares

Essa separacao facilita manutencao, entendimento e reaproveitamento de codigo.

## Fluxo de dados entre os modulos

1. O usuario interage com o menu principal em `app/menu.py`.
2. Ao cadastrar uma peca, o menu coleta os dados com ajuda de `app/utils.py`.
3. `app/cadastro.py` cria a peca e chama `app/validacao.py` para definir o status.
4. As pecas aprovadas sao processadas por `app/armazenamento.py`, que monta caixas fechadas e caixa aberta.
5. `app/relatorio.py` usa os dados cadastrados e o resultado do armazenamento para gerar os indicadores finais.

## Como a logica das caixas funciona

Somente pecas aprovadas entram nas caixas.

- Cada caixa suporta no maximo 10 pecas aprovadas.
- Sempre que existem 10 pecas aprovadas agrupadas, essa caixa e considerada fechada.
- Se sobrarem menos de 10 pecas aprovadas no final, elas formam uma caixa aberta.
- Quando uma peca aprovada e removida, as caixas nao sao alteradas manualmente.
  Em vez disso, o sistema recalcula todas as caixas com base na lista atual de pecas aprovadas.

Essa abordagem evita inconsistencias apos varios cadastros e remocoes.

## Como instalar

1. Tenha o Python 3 instalado na maquina.
2. Clone ou baixe este repositorio.
3. Acesse a pasta do projeto:

```bash
cd automacao_pecas
```

Nao ha dependencias externas.

## Como executar

Na pasta do projeto, execute:

```bash
python3 main.py
```

## Exemplo de uso

```text
==============================
 SISTEMA DE INSPECAO DE PECAS
==============================
1. Cadastrar nova peca
2. Listar pecas aprovadas
3. Listar pecas reprovadas
4. Remover peca cadastrada
5. Listar caixas fechadas
6. Gerar relatorio final
7. Sair

Escolha uma opcao: 1

Cadastro de nova peca
Informe o peso da peca (g): 100
Informe a cor da peca: azul
Informe o comprimento da peca (cm): 15

Peca cadastrada com sucesso.
ID: 1
Status: Aprovada

Escolha uma opcao: 6

========== RELATORIO FINAL ==========
Total de pecas cadastradas: 1
Total de pecas aprovadas: 1
Total de pecas reprovadas: 0
Quantidade de caixas fechadas: 0
Quantidade de pecas na caixa aberta: 1
Percentual de aprovacao: 100.00%
Percentual de reprovacao: 0.00%
=====================================
```

## Regras de negocio

- Uma peca so e aprovada se atender aos tres criterios ao mesmo tempo.
- Toda peca possui ID unico, peso, cor, comprimento e status.
- Apenas pecas aprovadas vao para as caixas.
- Cada caixa comporta ate 10 pecas aprovadas.
- Uma caixa com 10 pecas aprovadas e considerada fechada.
- A ultima caixa pode permanecer aberta com menos de 10 pecas.
- O relatorio final apresenta totais e percentuais da producao.

## Arquivos auxiliares

### `requirements.txt`

O projeto utiliza apenas a biblioteca padrao do Python, portanto nao ha dependencias externas para instalar.

### `.gitignore`

Ignora arquivos temporarios e pastas comuns de ambiente Python, como `__pycache__`, `.venv` e arquivos compilados.

## Possiveis melhorias futuras

- Salvar pecas em arquivo para manter dados entre execucoes
- Exportar relatorio para `.txt` ou `.csv`
- Adicionar testes automatizados
- Permitir filtros mais detalhados nas listagens
- Criar interface grafica no futuro

## Pronto para GitHub

O projeto foi organizado com estrutura clara, documentacao, separacao por modulos e arquivos auxiliares basicos, ficando pronto para publicacao em um repositorio GitHub.
