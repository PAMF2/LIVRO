# 06 · Um agente, uma sequência ou uma equipe

## Conceitos

Coordenação, especialização, recuperação e aprovação.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 06
```

O coordenador combina escopo, preço de catálogo e revisão. A publicação fica falsa.

[Código de entrada](../labs.py) · [Implementação associada](../../laboratorio_estudio.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Crie um manifesto incompleto e veja onde a decisão volta para revisão. Para inferência multiagente, aplique os mesmos contratos ao Agents SDK em ambiente de teste.

## Estudos da edição integral

- **Ferramentas de IA com contratos**. Um agente de proposta quer usar uma ferramenta que também manda e-mail, ainda que o piloto só exija rascunho. `python -m capitulos.simulador --estudo 22`.
- **Coordenador, especialista e execução em código**. A entrega da página requer redação, verificação de contrato e exportação. Uma etapa pode avançar sem todas as outras. `python -m capitulos.simulador --estudo 23`.
- **Especialista que ainda não pode executar**. O gerente consulta preço e chama revisor de contrato. Alguém solicita publicar no meio da execução. `python -m capitulos.simulador --estudo 41`.
- **Pesquisa em paralelo e agregação**. Lia quer preparar uma tese comercial com perguntas de clientes, material de produto e referências públicas. `python -m capitulos.simulador --estudo 42`.
- **Release com clientes em duas versões**. Farol tem clientes com interface antiga e nova. A exportação mudou de lugar. `python -m capitulos.simulador --estudo 36`.
