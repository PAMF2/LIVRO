# 09 · Coloque a operação em uso e mantenha a saída manual

## Conceitos

Liberação por avaliação, aprovação humana, retorno à última versão e observabilidade.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 09
```

A candidata aparece elegível para revisão. A versão promovida continua falsa.

[Código de entrada](../labs.py) · [Implementação associada](../../capitulos/labs.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Introduza de propósito uma regressão numa cópia e confirme que o fluxo bloqueia a promoção.

## Estudos da edição integral

- **Fila offline, retry e duplicidade**. A máquina reinicia depois de gerar uma proposta. A entrada volta para a fila sem saber se já houve gravação. `python -m capitulos.simulador --estudo 9`.
- **Privacidade, custo e rota híbrida**. Um briefing com dados de cliente tem cláusulas em português e anexos que o modelo local interpreta mal. `python -m capitulos.simulador --estudo 10`.
- **Modelo de dados da operação**. Vendas, entrega e caixa usam o mesmo cliente, mas a planilha duplicou três grafias do nome. `python -m capitulos.simulador --estudo 21`.
- **Recuperação, auditoria e continuidade**. Às 18h a atualização deixou de achar documentos novíssimos. Os clientes ainda têm prazos. `python -m capitulos.simulador --estudo 29`.
- **Estúdio: margem e pós-venda**. O projeto foi entregue na sexta, o cliente acrescentou três horas de revisão e a próxima campanha ainda não tem data. `python -m capitulos.simulador --estudo 14`.
