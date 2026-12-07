# LIVRO

Código de apoio de **A empresa de uma pessoa**. Este projeto reúne exemplos executáveis de arquitetura AI-native para uma operação de serviços. Os casos empresariais citados nas [fontes](fontes.md) são relatos públicos. Os scripts usam dados fictícios e implementações próprias para ensinar os mecanismos. O PDF do livro circula separadamente.

## Capítulos da edição de leitura

[Conceitos, implementação e exercícios dos nove capítulos](capitulos/README.md).

## Começar com Python 3.11+

Não há dependências externas para os testes e laboratórios offline.

```sh
python -m unittest discover -s tests -v
python laboratorio_estudio.py contexto
python laboratorio_estudio.py multi
python laboratorio_estudio.py avaliar
python agentes_business.py verificar
python agentes_business.py comparar
python agentes_business.py treinar
```

O catálogo do laboratório retorna R$ 1.050 para três criativos. O contexto aprovado do estúdio fictício retorna a fonte CON-014 e R$ 3.200. No teste de entrega, uma regra antiga deixa passar uma peça duplicada e a candidata sinaliza revisão. O exercício de treinamento altera pesos de uma política pequena de escolha de desconto.

## Conectar um modelo de verdade

Com Ollama rodando e um modelo local compatível com saídas estruturadas já instalado:

```sh
python operacao.py --provider ollama --model NOME_DO_MODELO --input exemplos/pedido.txt
```

Com uma chave de um projeto de testes em OPENAI_API_KEY e um modelo da OpenAI disponível para ele:

```sh
python operacao.py --provider openai --model NOME_DO_MODELO --input exemplos/pedido.txt
```

A segunda opção faz uma chamada pela rede e pode gerar cobrança. O input de exemplo é inventado. A execução imprime um rascunho e não envia mensagens, cobra clientes ou altera CRM. Nos dois adaptadores, o modelo extrai campos; o preço vem da tabela em código. Os testes offline exercitam o contrato sem credenciais.

## Mapa dos exemplos

| Arquivo | Demonstração |
| --- | --- |
| operacao.py | Adaptadores de inferência, busca de contexto por identidade, catálogo e rascunho idempotente em SQLite |
| laboratorio_estudio.py | Composição de funções especializadas, separação de fontes e detecção de regressões |
| agentes_business.py | Extração local, payload híbrido, verificador, comparação de políticas e REINFORCE didático |
| tests/test_implementation.py | Testes reproduzíveis de preço, contexto, aprovação, avaliação e recompensa |
| fontes.md | Estudos de caso e documentação primária |

A aprovação do SQLite registra uma versão local. Uma integração de produção ainda precisa de autenticação, autorização por operação, políticas de retenção, testes próprios e um processo de recuperação. A validação de um trecho literal ajuda a revisão; ela não prova sozinha que a interpretação do modelo está correta.

## Edição de 400 páginas: IA local e operação inteira

```sh
python local_operacao.py estudio
python local_operacao.py saas
python local_operacao.py creator
python jornada.py estudio
python jornada.py saas --ate 3
python jornada.py creator
python -m unittest discover -s tests -v
```

O primeiro arquivo demonstra recuperação lexical em SQLite FTS5 com filtros de conta, produto e estado aprovado. O segundo demonstra as passagens da aquisição ao pós-venda e rejeita etapas fora de ordem, fonte errada e IDs conflitantes. As duas demonstrações são offline e usam dados fictícios.

```sh
python local_operacao.py benchmark --model NOME_DO_MODELO --repetir 3
```

O benchmark requer o Ollama rodando e um modelo local instalado. Ele mede três casos de extração de quantidade, acerto e latência. Execute em lotes representativos antes de escolher um modelo para operação. A agregação é testada offline com respostas simuladas.
