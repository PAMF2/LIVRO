# Conceitos e implementações por capítulo
Rode os comandos a partir da raiz do repositório, com Python 3.11 ou superior. Os laboratórios principais usam dados fictícios e funcionam offline. O benchmark com modelo requer um runtime instalado.
| Capítulo | Conceito | Comando |
| --- | --- | --- |
| [01 · A empresa que cabe na semana](01/README.md) | Capacidade finita, baseline e custo da revisão. | `python -m capitulos.labs 01` |
| [02 · Da pergunta do comprador à proposta aceita](02/README.md) | Rastrear origem, separar intenção de compromisso e aprovar uma versão exata. | `python -m capitulos.labs 02` |
| [03 · Da aprovação ao pós-venda](03/README.md) | Máquina de estados e fonte verificável por etapa. | `python -m capitulos.labs 03` |
| [04 · IA local na máquina que você já usa](04/README.md) | Latência, revisão humana, janela de contexto e inferência estruturada. | `python -m capitulos.labs 04` |
| [05 · Contexto, recuperação e memória do negócio](05/README.md) | Escopo da conta, estado da fonte e recuperação de trechos. | `python -m capitulos.labs 05` |
| [06 · Um agente, uma sequência ou uma equipe](06/README.md) | Coordenação, especialização, recuperação e aprovação. | `python -m capitulos.labs 06` |
| [07 · Avalie o pipeline, depois compare modelos](07/README.md) | Gabarito, regressão, erro crítico e custo líquido. | `python -m capitulos.labs 07` |
| [08 · Melhoria recorrente e RLVR](08/README.md) | Verificador, comparação de instruções e treinamento da política. | `python -m capitulos.labs 08` |
| [09 · Coloque a operação em uso e mantenha a saída manual](09/README.md) | Liberação por avaliação, aprovação humana, retorno à última versão e observabilidade. | `python -m capitulos.labs 09` |

## Bancada da edição integral

A bancada executa mudanças controladas de identidade, fonte, quantidade, valor, versão e estado. Cada estudo tem um projeto fictício. A referência confere quantidade e soma; a candidata confere também a autoridade, a origem e a continuidade. Ambas devolvem somente uma decisão de revisão.

```sh
python -m capitulos.simulador --estudo 12
python -m capitulos.simulador --estudo 12 --caso desconto
python -m unittest discover -s tests -v
```

O campo esperado vem da lista de casos e é comparado aos bloqueios executados pela candidata em 630 cenários. Os dados são inventados. Os relatórios mostram diferenças de regras, sem medir qualidade de um modelo nem resultados de empresas reais. O PDF usa uma seleção desses ensaios dentro dos capítulos.

[Mapa dos 45 estudos](estudos.md) com vínculo a cada capítulo.
