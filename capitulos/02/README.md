# 02 · Da pergunta do comprador à proposta aceita

## Conceitos

Rastrear origem, separar intenção de compromisso e aprovar uma versão exata.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 02
```

Veja três criativos no catálogo por 105000 centavos; a aprovação em P-073 é local e rejeita o resumo em outro projeto.

[Código de entrada](../labs.py) · [Implementação associada](../../operacao.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Crie um rascunho novo com valor diferente e confira que o resumo da versão anterior não serve para aprová-lo.

## Estudos da edição integral

- **Estúdio: qualificar e propor**. Uma indicação diz “quero uma LP até a feira”. Data da feira, fonte e quem aprova ainda são desconhecidos. `python -m capitulos.simulador --estudo 12`.
- **Dicionário de uma proposta**. “Uma página e criativos extras para a feira” cita mais de um item, sem quantidade completa. `python -m capitulos.simulador --estudo 33`.
- **Preço com prazo condicional**. Campanha custa R$ 3.250, com entrega no dia 16 se os insumos chegarem até dia 12. `python -m capitulos.simulador --estudo 34`.
- **Exigir respostas com estrutura**. A mensagem pede quatro cortes, menciona que dois ficaram prontos e termina com “que tal mais um formato?”. `python -m capitulos.simulador --estudo 4`.
- **Aprovar conteúdo e operações**. Uma proposta revisada às dez mudou às onze após troca de escopo. `python -m capitulos.simulador --estudo 24`.
