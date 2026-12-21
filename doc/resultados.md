# Decisão experimental | O que usar em cada etapa

[Mapa](00.md) · [Método](10.md) · [Testes](../saida/testes.txt)

O relatório Fatura Aberta motivou a separação de papéis. Todos os valores abaixo vêm deste laboratório de gás. Os dados são pequenos, sintéticos e criados pelo mesmo autor das regras. Servem para aprender a comparar alternativas.

## 1 · Leitura de imagens

Tesseract 5.5.0, idioma inglês, cinco campos normalizados por conta. A mediana em milissegundos inclui abertura, renderização, reconhecimento e extração no ambiente da execução. Cada imagem foi medida uma vez por configuração.

| Grupo | Modo | Campos exatos | Contas completas | Mediana |
|---|---|---:|---:|---:|
| Treino | 6 | 175/180 | 31/36 | 328 |
| Treino | 11 | 151/180 | 20/36 | 352,5 |
| Validação | 6 | 60/60 | 12/12 | 316,5 |
| Validação | 11 | 50/60 | 6/12 | 349,5 |
| Teste | 6 | 57/60 | 9/12 | 308 |
| Teste | 11 | 46/60 | 6/12 | 353,5 |

**Escolha para estas imagens** · Modo 6 com revisão humana. Na validação recuperou todas as contas. No teste, acertou 95% dos campos e 75% das contas. Em G052, G056 e G059 houve espaços no valor monetário que o extrator recusou. São falhas do conjunto leitor e extrator. Não houve ajuste dos pesos do Tesseract.

Abra [os registros individuais](../saida/leituras.json). As imagens variam posição, fonte, inclinação e resolução. Cada grupo contém casos limpos, inclinados e reduzidos. Há padrões de consumo e desvios repetidos entre grupos. Não treine um detector de divergência nesse conjunto para inferir desempenho real. Amplie com distribuições, famílias de documentos e dispositivos independentes.

## 2 · Motor de cobrança

O [gerador](../gerar_base.py) usa uma fórmula por intervalos. O [motor](../motor.py) usa um laço sobre os degraus. Com os fatos rotulados, as 60 comparações de valor, diferença e classificação passaram. A repetição de padrões e a mesma origem das regras limitam essa evidência. O resultado não inclui erros de captura. Confira também os 12 testes automatizados.

## 3 · Qual documento responde?

São 32 perguntas de treino, 16 de validação e 16 de teste. Para comparar ordenação, o avaliador considera a primeira fonte sem o limiar do atendimento. Uma lista vazia conta como erro. Os classificadores sempre escolhem uma classe.

| Método | Validação | Teste | F1 macro no teste | Kappa no teste |
|---|---:|---:|---:|---:|
| Jaccard | 13/16 | 11/16 | 0,7238 | 0,6000 |
| EmbedderHash | 13/16 | 10/16 | 0,6042 | 0,5000 |
| Híbrido com vocabulário | 14/16 | 12/16 | 0,7417 | 0,6667 |
| Regressão logística por palavras | 12/16 | 13/16 | 0,8056 | 0,7500 |
| Regressão logística por caracteres | 12/16 | 13/16 | 0,8056 | 0,7500 |

**Escolha didática** · A híbrida foi melhor na validação e devolve o item citável. Os classificadores empataram na maior contagem observada no teste e só devolvem o documento. Para usá-los como roteadores, avalie em novas perguntas a chance de perder a fonte correta antes da recuperação. Para uma pergunta sobre juros, a palavra cálculo pode favorecer N04, embora a exclusão de juros esteja em N03.2.

A pergunta sobre tolerância em centavos foi usada para ajustar o vocabulário e reaparece no teste. Isso favorece a híbrida. O resultado é exploratório. A versão seguinte deve reservar perguntas externas antes do ajuste. Não escolha parâmetros pelo conjunto de teste.

**Comparação pareada** · De 16 perguntas, a híbrida ganhou duas e perdeu zero contra o EmbedderHash. O teste exato bilateral de McNemar deu p = 0,50. Em 10.000 reamostragens pareadas com semente 42, o intervalo percentil aproximado de 95% para o ganho foi de 0 a 31,25 pontos percentuais. O ganho observado foi de 12,5 pontos. O conjunto é insuficiente para declarar superioridade ou equivalência. Consulte [métricas](../saida/metricas.json) e [erros](../saida/perguntas.json).

## 4 · Modelo de linguagem

A integração Ollama foi verificada por simulação da resposta. Não houve inferência neural local nem medição de qwen3:4b, bge-m3 ou modelos de visão. O primeiro é candidato para seleção de fontes, o segundo para representações semânticas. Não há fundamento para classificá-los por velocidade nesta máquina.

Para medir a seleção, siga o [roteiro](../README.md). Registre modelo, versão, computador, tempo de aquecimento e grupo. Separe acerto da fonte, pertinência do item, quantidade de abstenções, reservas e tempo. Se o sistema responder com a reserva em todas as consultas, não há evidência de contribuição do modelo. Peça a dois revisores que rotulem o item aceito antes de comparar respostas. O gabarito atual permite medir apenas a norma.

## 5 · Próximo experimento

Defina primeiro uma lista inédita de perguntas com sinônimos, casos fora de escopo e perguntas sobre duas normas. Congele os rótulos. Compare o extrato simples e a seleção local no mesmo lote. Para cada erro anote se a fonte correta estava entre as três candidatas. Se estava ausente, investigue recuperação. Se estava presente, investigue seleção. Se foi citada corretamente e a resposta ficou insuficiente, reveja o tamanho dos blocos.
