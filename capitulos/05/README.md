# 05 · Contexto, recuperação e memória do negócio

## Conceitos

Escopo da conta, estado da fonte e recuperação de trechos.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 05
```

Procure norte-contrato, farol-ajuda e o bloqueio da foto de cliente sem licença.

[Código de entrada](../labs.py) · [Implementação associada](../../local_operacao.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Adicione um artigo arquivado com as mesmas palavras que o aprovado. A busca deve continuar devolvendo apenas a fonte vigente.

## Estudos da edição integral

- **RAG lexical antes de vetores**. A pergunta “quantas revisões” pode bater na proposta antiga, no contrato aprovado e no documento de outro cliente. `python -m capitulos.simulador --estudo 5`.
- **Embeddings com verificação**. “Quero levar minha lista para outra ferramenta” não menciona CSV, mas pode ser a intenção de exportar. `python -m capitulos.simulador --estudo 6`.
- **Micro-SaaS: suporte com estado**. A pessoa pergunta onde exportar CSV. Dois artigos existem, um atual e um arquivado; a conta também pode não estar verificada. `python -m capitulos.simulador --estudo 16`.
- **Busca de contexto com duas contas**. Norte e Sul têm contratos com a mesma descrição de serviço. `python -m capitulos.simulador --estudo 39`.
- **Calendário versus conversa resumida**. Um chat resumido diz “sexta”, mas a ata condiciona a entrega à chegada de fotos. `python -m capitulos.simulador --estudo 40`.
