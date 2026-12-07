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

## Estudos da edição integral

- **Escolher o servidor**. Você recebe três pedidos e quer extrair cliente, quantidade e prazo no próprio computador. `python -m capitulos.simulador --estudo 1`.
- **Dimensionar modelo e memória**. Um notebook de uso diário precisa atender resumos sem travar as outras ferramentas. `python -m capitulos.simulador --estudo 2`.
- **Medir tempo total**. Um agente local extrai quantidade em 2 segundos, mas o dono leva quase um minuto para verificar se inventou informação. `python -m capitulos.simulador --estudo 3`.
- **Documentos e OCR**. Um PDF de compra contém texto digitável e dois anexos escaneados. O dono precisa conferir valor e vencimento. `python -m capitulos.simulador --estudo 7`.
- **Batch em horário de pico**. Uma máquina recebe dez notas de briefing enquanto Lia está em chamada. `python -m capitulos.simulador --estudo 37`.
