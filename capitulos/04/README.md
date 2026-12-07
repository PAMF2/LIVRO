# 04 · IA local na máquina que você já usa

## Conceitos

Latência, revisão humana, janela de contexto e inferência estruturada.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 04
```

O exemplo offline compara 53 e 32 segundos totais. O modelo B vence embora gaste mais na inferência.

[Código de entrada](../labs.py) · [Implementação associada](../../local_operacao.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Para usar um modelo instalado, rode python local_operacao.py benchmark --model MODELO_LOCAL --repetir 3. Registre a primeira chamada separadamente.
