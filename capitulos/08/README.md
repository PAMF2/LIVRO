# 08 · Melhoria recorrente e RLVR

## Conceitos

Verificador, comparação de instruções e treinamento da política.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 08
```

O verificador rejeita o desconto indevido. A candidata segue pendente e o treino de brinquedo altera probabilidades das ações.

[Código de entrada](../labs.py) · [Implementação associada](../../agentes_business.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Teste uma proposta aritmeticamente correta com desconto sem aprovação. Escreva um segundo teste separado para qualidade subjetiva.

## Estudos da edição integral

- **Recompensa e contraexemplos**. Passaram três arquivos quadrados, todos cópias; a pontuação de formato parece perfeita. `python -m capitulos.simulador --estudo 27`.
- **RLVR e quando não treinar**. A empresa quer extrair termos úteis e calcular preço certo. O cálculo já tem solução determinística. `python -m capitulos.simulador --estudo 28`.
- **O verificador é uma escolha de produto**. Recompensar preço final correto ensina a ignorar a autorização de desconto. `python -m capitulos.simulador --estudo 45`.
- **Escolher esquema por erro observado**. Planilha registra o total sem moeda e documentos em PDF misturam data de emissão e vencimento. `python -m capitulos.simulador --estudo 38`.
- **Áudio e notas locais**. Uma conversa autorizada tem duas vozes e três decisões. Uma frase vem como hipótese e outra é compromisso. `python -m capitulos.simulador --estudo 8`.
