# 03 · Da aprovação ao pós-venda

## Conceitos

Máquina de estados e fonte verificável por etapa.

## Implementação

Na raiz do LIVRO:

```sh
python -m capitulos.labs 03
```

O roteiro roda estúdio, SaaS e creator com cinco eventos por negócio. Cada próximo estado vem da fonte prevista.

[Código de entrada](../labs.py) · [Implementação associada](../../jornada.py) · [Testes](../../tests/test_capitulos.py)

## Exercício

Execute python jornada.py saas --ate 3 para localizar o próximo marco. Tente pular do cadastro para renovação em um teste local.

## Estudos da edição integral

- **Estúdio: produzir e aprovar**. Depois da proposta aceita, a criação recebe login, textos e fontes. Dois criativos quadrados e um vertical foram exportados. `python -m capitulos.simulador --estudo 13`.
- **Micro-SaaS: primeiro valor**. Caio vende um SaaS de relatórios. Um novo cadastro abre a conta, mas nunca importa uma fonte e cancela na semana seguinte. `python -m capitulos.simulador --estudo 15`.
- **Creator: pesquisa e produção**. Nina vende guias sobre organização do trabalho. Tem cartas próprias, depoimentos e imagens recebidas de clientes. `python -m capitulos.simulador --estudo 18`.
- **Creator: catálogo, venda e distribuição**. Uma venda de ebook deveria entregar a versão 1.2, mas o checkout ainda aponta para o arquivo antigo de teste. `python -m capitulos.simulador --estudo 19`.
- **Eventos de pagamento e entrega**. O Caderno expõe a amostra pública e o comprador abre checkout sem pagar. `python -m capitulos.simulador --estudo 35`.
