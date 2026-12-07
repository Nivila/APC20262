# Sistema Comparativo da PDAD 2024

Trabalho final de APC (Algoritmos e Programação de Computadores). Autora: **Nívila Horrana**, dezembro de 2026.

O programa compara regiões administrativas do Distrito Federal usando os dados reais da
**PDAD 2024** (Pesquisa Distrital por Amostra de Domicílios, do IPEDF) e gera um relatório em PDF
com um gráfico de barras.

## Como usar

O programa foi feito para **Windows**.

```
pip install -r requirements.txt
python main.py
```

Execute de dentro da pasta do projeto, porque os dados são lidos da pasta `dados/`.

Menu principal:

| Opção | O que faz |
|---|---|
| 1 | Escolhe um tema (renda, ensino superior, transporte público, casa quitada, plano de saúde) |
| 2 | Escolhe as regiões administrativas, uma por vez. Dá para escolher quantas quiser (mínimo 2) |
| 3 | Gera um PDF por tema escolhido, na pasta onde o programa está rodando |
| 0 | Encerra o programa |

O PDF tem um cabeçalho (título, autora, data) e um gráfico de barras com o valor de cada região.
Exemplo de nome:
`relatorio_comparativo_renda_per_capita_Ceilândia_Gama_2026-12-14.pdf`

## Os dados

Os arquivos ficam em:

- `moradores.csv`: uma linha para cada pessoa entrevistada
- `domicilios.csv`: uma linha para cada casa entrevistada
- `dicionario_de_variaveis_pdada_2024_público.xlsx`: explica o que é cada coluna e o que significa cada número

Colunas que eu usei (todas consultadas no dicionário):

| Tema | Arquivo | Coluna | Significado |
|---|---|---|---|
| Renda per capita | domicilios | `renda_domiciliar_pc` | renda por pessoa da casa (99999 = sem informação) |
| Ensino superior | moradores | `idade_calculada`, `H11`, `H12` | idade; curso mais alto (14 a 17 = faculdade ou pós); concluiu (1 = sim) |
| Transporte público | moradores | `I09_9` | transporte para o trabalho (1 = ônibus, 4 = metrô, 99999 = não trabalha) |
| Casa quitada | domicilios | `B03` | situação da casa (1 = própria e já paga) |
| Plano de saúde | moradores | `G05` | tem plano de saúde (1 = sim) |
| Região | os dois | `localidade` | código da região (aba `anexo_1` do dicionário) |

Os valores são uma conta simples sobre a amostra (porcentagem ou média). Eles não usam o peso
amostral da pesquisa, então podem ficar um pouco diferentes dos números oficiais do IPEDF.

## Como o projeto evoluiu

**1. Menu.** Comecei pelo que eu já sabia fazer depois das primeiras aulas: o menu com `while True`,
`input`, `if/elif` e listas para guardar o tema e as regiões escolhidas. Também coloquei a
verificação para o usuário não escolher a mesma opção duas vezes. Os temas eu escolhi olhando o
dicionário de variáveis da PDAD.

**2. Dados e PDF, com ajuda.** Eu tinha tido só duas aulas de pandas e não sabia como ler os
arquivos, filtrar por região e transformar isso em gráfico. Para essa parte usei ajuda de algumas bibliotecas no
google e material de apoio disponibilizado via wpp além de consultas com a IA quando eu não sabia MESMO.
O python é uma ferramenta muito mais fácil e será muito útil no meu dia a dia, achei bem mais simples
do que a linguagem C, mas preciso melhorar bastante ainda.


## O que eu aprendi

- Ler um CSV com pandas e entender que ele vira uma tabela (DataFrame)
- Filtrar linhas de uma tabela com uma condição
- Usar o dicionário de variáveis para descobrir o que cada código significa (ex.: 99999 = não se aplica)
- Calcular porcentagem com `len(parte) / len(total) * 100`
- Fazer gráfico de barras com Matplotlib e salvar em PDF
