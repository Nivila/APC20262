# Sistema Comparativo da PDAD 2024

Trabalho final de APC
Nívila Horrana
14/12/2026

---

## O que o programa faz

Menu no terminal com 3 opções:

1. Selecionar o tema
2. Selecionar as regiões administrativas (no mínimo 2, mas pode escolher quantas quiser)
3. Imprimir o relatório em PDF

O PDF sai na mesma pasta onde o programa está rodando, com meu nome, a data e o gráfico.

---

## Os dados

Usei os arquivos da PDAD 2024 que estão na pasta `dados`:

- moradores.csv (uma linha por pessoa)
- domicilios.csv (uma linha por casa)
- dicionário de variáveis (xlsx), que foi onde eu descobri o que cada coluna significa

Os 5 temas que eu escolhi:

- Renda per capita
- Ensino superior (25 anos ou mais)
- Transporte público para ir trabalhar
- Casa própria já quitada
- Plano de saúde

---

## Como o código calcula

Primeiro separo só as pessoas da região escolhida:

```python
mor = moradores[moradores['localidade'] == codigo]
```

Depois filtro quem tem o que eu quero e faço a porcentagem:

```python
temPlano = mor[mor['G05'] == 1]
valor = len(temPlano) / len(mor) * 100
```

Detalhe que eu tive que aprender: no dicionário o 99999 quer dizer "não se aplica", então
tem que tirar essas linhas antes de fazer a conta.

---

## Exemplo 1: renda, 2 regiões

Águas Claras x Ceilândia

![exemplo 1](exemplos/exemplo1.png)

Renda por pessoa de Águas Claras deu mais que o triplo da Ceilândia (R$ 4965 contra R$ 1555).

---

## Exemplo 2: ensino superior, 4 regiões

Águas Claras, Vicente Pires, Taguatinga e Samambaia

![exemplo 2](exemplos/exemplo2.png)

---

## Exemplo 3: transporte público, 3 regiões

Recanto das Emas, Riacho Fundo II e Gama

![exemplo 3](exemplos/exemplo3.png)

No Recanto e no Riacho Fundo II mais da metade dos trabalhadores vai de ônibus ou metrô.

---

## Exemplo 4: plano de saúde, todas as 11 regiões

![exemplo 4](exemplos/exemplo4.png)

Esse é pra mostrar que dá pra escolher quantas regiões quiser (o bônus).


Obrigada!
