# 07 · Avalie o pipeline, depois compare modelos

## Conceitos

Gabarito, regressão, erro crítico e custo líquido.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 07
```

Compare quatro entregas. A regra nova sinaliza o arquivo duplicado que passava pela regra anterior.

[Código de entrada](../labs.py) · [Implementação associada](../../laboratorio_estudio.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Adicione um quinto caso com dois arquivos de conteúdo exclusivo no mesmo formato. A mudança deve continuar aceitando o exemplo correto.

## Estudos da edição integral

- **Micro-SaaS: retenção e release**. Um grupo reabre chamados depois de uma estreia de versão. Parte dos pedidos é dúvida; outra parte aponta regressão. `python -m capitulos.simulador --estudo 17`.
- **Creator: suporte editorial e ofertas seguintes**. Compradores perguntam se um comando funciona em Windows. Parte usa outro runtime e recebe um erro. `python -m capitulos.simulador --estudo 20`.
- **Avaliar recuperação e resposta**. Um modelo entrega resposta boa com fonte errada. Outro tem texto simples e aponta exatamente ao contrato. `python -m capitulos.simulador --estudo 26`.
- **Defeito no teste, não no modelo**. O manifesto passa quando só a quantidade é observada e as três imagens são iguais. `python -m capitulos.simulador --estudo 43`.
- **Dataset de decisão sem vazamento**. Sessões de mesma campanha têm textos quase iguais, e versões caíram em treino e teste. `python -m capitulos.simulador --estudo 44`.
