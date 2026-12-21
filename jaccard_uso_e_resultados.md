# Demonstração do Uso do Índice de Jaccard no GasLab: Arquivos, Resultados Internos e Resultados Externos

Este documento demonstra concretamente como o **Índice de Jaccard** é empregado no projeto GasLab, mapeia todos os arquivos envolvidos na sua execução e documentação e apresenta os **resultados internos** (conjuntos de tokens, interseções, uniões, frações e causas reais de acertos e erros em memória) e os **resultados externos** (saídas gravadas em disco, terminal, caderno interativo e métricas comparativas oficiais). Todos os valores apresentados foram apurados diretamente a partir do código-fonte e dos arquivos de saída do projeto.

---

## 1. Como o Jaccard Opera no Projeto (Duas Rotas de Uso)

No GasLab, o Índice de Jaccard atua em **duas frentes simultâneas**, ambas centralizadas no módulo [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py):

1. **Rota Direta — Modo `lexico` (Jaccard Puro):** compara o conjunto de tokens normalizados da pergunta ($A$) contra o conjunto de tokens de cada um dos doze trechos normativos ($B$) usando exclusivamente $J(A, B) = \frac{|A \cap B|}{|A \cup B|}$. Essa rota é usada como método independente nas comparações do avaliador experimental ([avaliar.py](file:///F:/CURSOEMCURSO/GasLab/avaliar.py)) e na inspeção de ranking do caderno ([Laboratorio.ipynb](file:///F:/CURSOEMCURSO/GasLab/Laboratorio.ipynb)).
2. **Rota Integrada — Modo `hibrido` (Metade Base do Atendimento Padrão):** combina a nota do Jaccard com a similaridade de cosseno do `EmbedderHash` pela média $\frac{\text{cosseno} + \text{jaccard}}{2}$, somando `+0,35` quando há correspondência no pequeno vocabulário de domínio. Como a função `responder` de [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py) chama `buscar` no modo padrão `hibrido`, o Jaccard participa diretamente de toda consulta feita pelo terminal, pelos testes automatizados e pela comparação com o modelo local.

---

## 2. Mapa Completo dos Arquivos Usados

O fluxograma abaixo mostra como os arquivos do projeto se conectam desde as fontes normativas e perguntas até os artefatos de saída onde o Jaccard é medido e registrado.

```mermaid
flowchart TD
    N["normas/N01.pdf .. N04.pdf<br/>+ edicao.json"] --> M["motor.py<br/>verificar() garante integridade"]
    M --> B["busca.py<br/>tokens() · indice() · buscar() · responder()"]
    P["perguntas.txt<br/>64 perguntas (32 treino / 16 val / 16 teste)"] --> A["avaliar.py<br/>executa lexico e hibrido"]
    B --> A
    B --> L["Laboratorio.ipynb<br/>Etapas 8 e 10"]
    B --> T["test_lab.py<br/>testes via responder()"]
    B --> CL["comparar_local.py<br/>extrato vs modelo"]
    A --> SP["saida/perguntas.json<br/>previsões por pergunta"]
    A --> SM["saida/metricas.json<br/>acertos, Macro-F1 e Kappa"]
    SP --> CL
    CL --> SL["saida/local_validacao.json<br/>saida/local_teste.json"]
    SM --> DOC["doc/07.md e doc/resultados.md<br/>conceito e análise final"]
```

| Arquivo | Papel no Uso do Jaccard | Tipo de Participação |
|---|---|---|
| [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py) | Implementa `tokens()`, monta os 12 conjuntos $B$ em `indice()`, calcula `jaccard = len(a & b) / len(a \| b)` em `buscar()` (modos `lexico` e `hibrido`) e entrega respostas em `responder()`. | Núcleo de execução |
| [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json) e `normas/N01.pdf`–`N04.pdf` | Fornecem os títulos e os 12 itens normativos verificados que originam os conjuntos $B$ em memória. | Fonte de dados |
| [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py) | Fornece `verificar()`, exigido por `busca.indice()` para impedir que o Jaccard opere sobre normas alteradas. | Portão de integridade |
| [perguntas.txt](file:///F:/CURSOEMCURSO/GasLab/perguntas.txt) | Fornece as 64 perguntas rotuladas usadas para testar o modo `lexico` e o modo `hibrido`. | Base de avaliação |
| [avaliar.py](file:///F:/CURSOEMCURSO/GasLab/avaliar.py) | Roda `buscar(q, 'lexico', base)` e `buscar(q, 'hibrido', base)` nas 64 perguntas, apura métricas na validação e no teste e grava as saídas. | Orquestrador experimental |
| [saida/perguntas.json](file:///F:/CURSOEMCURSO/GasLab/saida/perguntas.json) | Registra externamente, pergunta por pergunta, a norma prevista pela coluna `"lexico"` (Jaccard puro) e `"hibrido"` (Jaccard combinado). | Resultado externo detalhado |
| [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json) | Registra acertos, Macro-F1 e Kappa de Cohen de `"lexico"` na validação e no teste, ao lado dos outros 4 métodos. | Resultado externo consolidado |
| [comparar_local.py](file:///F:/CURSOEMCURSO/GasLab/comparar_local.py), [saida/local_validacao.json](file:///F:/CURSOEMCURSO/GasLab/saida/local_validacao.json) e [saida/local_teste.json](file:///F:/CURSOEMCURSO/GasLab/saida/local_teste.json) | Executam e gravam o modo `extrato` (atendimento via `responder()`, que usa o modo `hibrido` com Jaccard e limiar mínimo `0,12`) frente ao modelo local. | Resultado externo indireto |
| [Laboratorio.ipynb](file:///F:/CURSOEMCURSO/GasLab/Laboratorio.ipynb) | Na Etapa 8 imprime ao vivo as pontuações internas do modo `lexico` versus `hash` e `hibrido`; na Etapa 10 lê `metricas.json` e `perguntas.json`. | Inspeção interativa |
| [test_lab.py](file:///F:/CURSOEMCURSO/GasLab/test_lab.py) | Valida `responder()` (em `test_auditor`, `test_abstencao` e `test_local_simulado`), exercitando indiretamente a pontuação híbrida com Jaccard. | Verificação automatizada |
| [doc/07.md](file:///F:/CURSOEMCURSO/GasLab/doc/07.md) e [doc/resultados.md](file:///F:/CURSOEMCURSO/GasLab/doc/resultados.md) | Explicam a fórmula de Jaccard no sistema e consolidam a interpretação crítica dos resultados experimentais. | Documentação |

---

## 3. Resultados Internos Apurados (Em Memória)

Os **resultados internos** correspondem às estruturas intermediárias que o programa constrói em memória durante a execução — invisíveis nos arquivos finais de saída, mas determinantes para explicar cada acerto e cada erro observado externamente.

### 3.1. Os 12 Conjuntos Canônicos ($B$) Gerados por `busca.indice()`

A partir de [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json), `busca.indice()` concatena o título de cada norma com cada um de seus três itens e aplica `set(tokens(trecho))`, formando doze conjuntos finitos com entre **11 e 16 tokens únicos**:

| Chave | Tamanho $\|B\|$ | Conjunto Interno de Tokens Canônicos ($B$) |
|---|---:|---|
| `N01.1` | 11 | `classe`, `cubicos`, `inteiras`, `leituras`, `m`, `medicao`, `medidor`, `metros`, `residencial`, `usa`, `vigencia` |
| `N01.2` | 11 | `anterior`, `atual`, `consumo`, `declarado`, `exija`, `igualdade`, `leitura`, `medicao`, `menos`, `vigencia`, `volume` |
| `N01.3` | 15 | `2026`, `competencia`, `dados`, `dezembro`, `exigem`, `incompativeis`, `janeiro`, `leituras`, `medicao`, `negativas`, `ou`, `regressao`, `revisao`, `vai`, `vigencia` |
| `N02.1` | 11 | `00`, `10`, `3`, `cobre`, `faixa`, `faixas`, `m`, `primeira`, `primeiros`, `progressivas`, `r` |
| `N02.2` | 14 | `00`, `10`, `20`, `4`, `ate`, `cobre`, `excedente`, `faixa`, `faixas`, `m`, `progressivas`, `r`, `segunda`, `somente` |
| `N02.3` | 16 | `00`, `20`, `5`, `acima`, `apenas`, `cobra`, `faixa`, `faixas`, `m`, `parcela`, `parcelas`, `progressivas`, `r`, `sobre`, `some`, `terceira` |
| `N03.1` | 13 | `00`, `8`, `consumo`, `disponibilidade`, `fixa`, `inclusive`, `mes`, `parcela`, `r`, `some`, `tarifa`, `total`, `zero` |
| `N03.2` | 16 | `desconto`, `esperado`, `faixas`, `fixa`, `ha`, `imposto`, `juros`, `multa`, `nao`, `nesta`, `ou`, `parcela`, `simulacao`, `soma`, `total`, `valor` |
| `N03.3` | 14 | `calcule`, `casas`, `centavos`, `cobrado`, `decimais`, `duas`, `fixa`, `inteiros`, `nao`, `negativo`, `parcela`, `tem`, `total`, `valor` |
| `N04.1` | 14 | `assinada`, `calcule`, `cobrado`, `cobranca`, `conferencia`, `diferenca`, `esperado`, `indica`, `maior`, `positivo`, `revisao`, `sinal`, `subtraindo`, `total` |
| `N04.2` | 13 | `acima`, `ate`, `centavo`, `confere`, `conferencia`, `diverge`, `esse`, `inclusive`, `limite`, `modulo`, `registre`, `revisao`, `tolerancia` |
| `N04.3` | 13 | `ausente`, `calculo`, `campos`, `conferencia`, `confirmacao`, `fora`, `humana`, `ou`, `regra`, `revisao`, `sem`, `suspenda`, `vigencia` |

Observe dois efeitos sutis já presentes nesse índice interno:
- O símbolo `m³` nas normas `N01.1`, `N02.1`, `N02.2` e `N02.3` perde o expoente `³` na filtragem ASCII e vira o token isolado `m`; já `R$ 3,00` vira os tokens `r`, `3` e `00`.
- O verbo `"é"` perde o acento e vira `"e"`, sendo removido pela lista de *stopwords*; já `"ou"` e `"sem"` não estão na lista de *stopwords* e permanecem nos conjuntos.

### 3.2. Cálculo Interno Passo a Passo do Caso Clássico (Etapa 8 de `Laboratorio.ipynb`)

Para a pergunta `"Qual a tolerância em centavos?"`, a função `tokens()` produz o conjunto $A = \{\text{centavos}, \text{tolerancia}\}$ ($|A| = 2$). Apenas dois trechos do corpus têm interseção não nula:

| Candidato | Interseção $A \cap B$ | Fração $\frac{\|A \cap B\|}{\|A \cup B\|}$ | Nota `lexico` (Jaccard) | Nota `hash` (Cosseno) | Nota `hibrido` ($\frac{\text{cos}+\text{jac}}{2} + \text{bônus}$) |
|---|---|---:|---:|---:|---:|
| **`N04.2`** | `['tolerancia']` | `1 / 14` | **0,0714** | 0,1768 | **0,4741** (`+0,35` por `tolerancia`) |
| **`N03.3`** | `['centavos']` | `1 / 15` | 0,0667 | **0,3536** | 0,2101 |

Esse detalhe interno evidencia o papel complementar do Jaccard: embora `hash` tenha errado essa pergunta (dando o dobro de nota para `N03.3` devido a uma colisão ou peso vetorial), o **Jaccard puro acertou `N04.2`** por margem estreita (`1/14` contra `1/15`), e no modo `hibrido` somou-se ao reforço de domínio para vencer com folga (`0,4741`).

### 3.3. Apuração Interna Completa na Validação (16 Perguntas)

| Alvo | Previsto (`lexico`) | Resultado | Pergunta | Conjunto $A$ | Top-1 Interno (Fração e Interseção) |
|---|---|---|---|---|---|
| `N01` | `N01` | Acerto | Qual é a competência válida? | `competencia`, `valida` | `N01.3 = 1/16 (0,0625)` [`competencia`] |
| `N01` | `N01` | Acerto | O consumo deve ser inteiro? | `consumo`, `deve`, `inteiro`, `ser` | `N01.2 = 1/14 (0,0714)` [`consumo`] |
| `N01` | `N01` | Acerto | O medidor usa metros cúbicos? | `cubicos`, `medidor`, `metros`, `usa` | `N01.1 = 4/11 (0,3636)` [`cubicos`, `medidor`, `metros`, `usa`] |
| `N01` | `N01` | Acerto | Qual a data de vigência? | `data`, `vigencia` | `N01.1 = 1/12 (0,0833)` [`vigencia`] |
| `N02` | `N01` | **Erro** | Como distribuir o consumo em faixas? | `consumo`, `distribuir`, `faixas` | `N01.2 = 1/13 (0,0769)` [`consumo`] empatado com `N02.1 = 1/13` [`faixas`] |
| `N02` | `N01` | **Erro** | Qual o preço da segunda parcela de volume? | `parcela`, `preco`, `segunda`, `volume` | `N01.2 = 1/14 (0,0714)` [`volume`] venceu `N03.1 = 1/16` [`parcela`] |
| `N02` | `N02` | Acerto | Qual o valor na terceira faixa? | `faixa`, `terceira`, `valor` | `N02.3 = 2/17 (0,1176)` [`faixa`, `terceira`] |
| `N02` | `N01` | **Erro** | Dez metros iniciais custam quanto? | `custam`, `dez`, `iniciais`, `metros` | `N01.1 = 1/14 (0,0714)` [`metros`] |
| `N03` | `N03` | Acerto | Quanto pago com consumo zero? | `consumo`, `pago`, `zero` | `N03.1 = 2/14 (0,1429)` [`consumo`, `zero`] |
| `N03` | `N03` | Acerto | Como somar a parcela fixa? | `fixa`, `parcela`, `somar` | `N03.1 = 2/14 (0,1429)` [`fixa`, `parcela`] |
| `N03` | `N03` | Acerto | Qual a taxa de disponibilidade? | `disponibilidade`, `taxa` | `N03.1 = 1/14 (0,0714)` [`disponibilidade`] |
| `N03` | `N03` | Acerto | O valor cobrado pode ser negativo? | `cobrado`, `negativo`, `pode`, `ser`, `valor` | `N03.3 = 3/16 (0,1875)` [`cobrado`, `negativo`, `valor`] |
| `N04` | `N04` | Acerto | Como interpretar cobrança a maior? | `cobranca`, `interpretar`, `maior` | `N04.1 = 2/15 (0,1333)` [`cobranca`, `maior`] |
| `N04` | `N04` | Acerto | Quando suspender o cálculo? | `calculo`, `quando`, `suspender` | `N04.3 = 1/15 (0,0667)` [`calculo`] |
| `N04` | `N04` | Acerto | Qual o limite de tolerância? | `limite`, `tolerancia` | `N04.2 = 2/13 (0,1538)` [`limite`, `tolerancia`] |
| `N04` | `N04` | Acerto | Por que confirmar os campos? | `campos`, `confirmar` | `N04.3 = 1/14 (0,0714)` [`campos`] |

### 3.4. Apuração Interna Completa no Teste (16 Perguntas)

| Alvo | Previsto (`lexico`) | Resultado | Pergunta | Conjunto $A$ | Top-1 Interno (Fração e Interseção) |
|---|---|---|---|---|---|
| `N01` | `N01` | Acerto | Como apurar o volume declarado? | `apurar`, `declarado`, `volume` | `N01.2 = 2/12 (0,1667)` [`declarado`, `volume`] |
| `N01` | `N01` | Acerto | Se a leitura regredir o que acontece? | `acontece`, `leitura`, `regredir` | `N01.2 = 1/13 (0,0769)` [`leitura`] |
| `N01` | `REVER` | **Erro (vazio)** | Posso informar frações de metro cúbico? | `cubico`, `fracoes`, `informar`, `metro`, `posso` | Lista vazia (`0` interseções em todos os 12 trechos) |
| `N01` | `REVER` | **Erro (vazio)** | Em quais meses vale a norma? | `meses`, `norma`, `quais`, `vale` | Lista vazia (`0` interseções em todos os 12 trechos) |
| `N02` | `N02` | Acerto | Como tarifar o excedente de 10? | `10`, `excedente`, `tarifar` | `N02.2 = 2/15 (0,1333)` [`10`, `excedente`] |
| `N02` | `N02` | Acerto | Quando começa a segunda faixa? | `comeca`, `faixa`, `quando`, `segunda` | `N02.2 = 2/16 (0,1250)` [`faixa`, `segunda`] |
| `N02` | `N02` | Acerto | Como funcionam as faixas progressivas? | `faixas`, `funcionam`, `progressivas` | `N02.1 = 2/12 (0,1667)` [`faixas`, `progressivas`] |
| `N02` | `N01` | **Erro** | Qual o custo dos primeiros metros cúbicos? | `cubicos`, `custo`, `metros`, `primeiros` | `N01.1 = 2/13 (0,1538)` [`cubicos`, `metros`] venceu `N02.1 = 1/14` [`primeiros`] |
| `N03` | `N04` | **Erro** | Entram juros no cálculo? | `calculo`, `entram`, `juros` | `N04.3 = 1/15 (0,0667)` [`calculo`] venceu `N03.2 = 1/18 (0,0556)` [`juros`] |
| `N03` | `N04` | **Erro** | Sem consumir pago algo fixo? | `algo`, `consumir`, `fixo`, `pago`, `sem` | `N04.3 = 1/17 (0,0588)` [`sem`] |
| `N03` | `N03` | Acerto | Há imposto sobre as faixas? | `faixas`, `ha`, `imposto`, `sobre` | `N03.2 = 3/17 (0,1765)` [`faixas`, `ha`, `imposto`] |
| `N03` | `N03` | Acerto | O total inclui disponibilidade? | `disponibilidade`, `inclui`, `total` | `N03.1 = 2/14 (0,1429)` [`disponibilidade`, `total`] |
| `N04` | `N04` | Acerto | Qual a tolerância em centavos? | `centavos`, `tolerancia` | `N04.2 = 1/14 (0,0714)` [`tolerancia`] venceu `N03.3 = 1/15` [`centavos`] |
| `N04` | `N04` | Acerto | O sinal positivo significa o quê? | `positivo`, `significa`, `sinal` | `N04.1 = 2/15 (0,1333)` [`positivo`, `sinal`] |
| `N04` | `N04` | Acerto | Quando pedir revisão humana? | `humana`, `pedir`, `quando`, `revisao` | `N04.3 = 2/15 (0,1333)` [`humana`, `revisao`] |
| `N04` | `N04` | Acerto | Com um centavo de diferença confere? | `centavo`, `confere`, `diferenca` | `N04.2 = 2/14 (0,1429)` [`centavo`, `confere`] |

### 3.5. Diagnóstico dos Seis Mecanismos Internos de Erro Apurados

A inspeção dos conjuntos acima revela exatamente **por que** o Jaccard errou nos casos da validação e do teste (e nos 5 erros do treino):

1. **Desempate alfabético em empate perfeito:** em *"Como distribuir o consumo em faixas?"*, `N01.2` (`consumo`) e `N02.1` (`faixas`) empatam rigorosamente em `1/13 (0,0769)`, e `N01.2` ganha apenas por vir antes na ordenação alfabética das chaves.
2. **Ruptura por singular/plural (causando `REVER`):** em *"Posso informar frações de metro cúbico?"*, os tokens `metro` e `cubico` não casam com `metros` e `cubicos` de `N01.1`, gerando interseção zero.
3. **Ruptura por gênero e flexão verbal (causando falso casamento em palavra fraca):** em *"Sem consumir pago algo fixo?"*, `consumir` e `fixo` não casam com `consumo` e `fixa` de `N03.1`; a única coincidência em todo o corpus passa a ser a palavra genérica `sem` em `N04.3` (`1/17`).
4. **Efeito do denominador menor derrotando a palavra-chave exata:** em *"Entram juros no cálculo?"*, tanto `N04.3` (`calculo`) quanto `N03.2` (`juros`) têm exatamente 1 palavra em comum, mas `N04.3` é três palavras mais curto (`1/15 = 0,0667` contra `1/18 = 0,0556`), levando o Jaccard a premiar o trecho errado.
5. **Abreviação de unidade versus escrita por extenso:** em *"Qual o custo dos primeiros metros cúbicos?"*, `N02.1` usa `m³` (que vira `m`), enquanto `N01.1` escreve `metros cúbicos` por extenso; assim `N01.1` faz 2 acertos (`2/13`) contra 1 de `N02.1` (`1/14`).
6. **Ausência de sinônimos e vocabulário fora do corpus:** em *"Em quais meses vale a norma?"* (e em *"Qual o preço progressivo?"*, *"Quando revisar a fatura?"* e *"Como verificar divergência?"* no treino), nenhuma forma exata coincide com os 12 trechos, devolvendo lista vazia (`REVER`).

---

## 4. Resultados Externos Apurados (Saídas Gravadas e Comparativas)

Os **resultados externos** são as saídas observáveis produzidas pelos comandos do projeto e persistidas nos arquivos de `saida\` e na análise de [doc/resultados.md](file:///F:/CURSOEMCURSO/GasLab/doc/resultados.md).

### 4.1. Desempenho Externo do Jaccard Puro (`lexico`) por Partição em `saida/perguntas.json`

| Partição | Total de Perguntas | Acertos (`lexico`) | Taxa de Acerto | Erros de Classe | Retornos `REVER` (Vazio) | Acertos do `hibrido` (com Jaccard) |
|---|---:|---:|---:|---:|---:|---:|
| **Treino** | 32 | 27 | 84,38% | 2 | 3 | 28 (87,50%) |
| **Validação** | 16 | 13 | 81,25% | 3 | 0 | 14 (87,50%) |
| **Teste** | 16 | 11 | 68,75% | 3 | 2 | 12 (75,00%) |
| **Total Geral** | **64** | **51** | **79,69%** | **8** | **5** | **54 (84,38%)** |

### 4.2. Comparação Externa Oficial em `saida/metricas.json` e `doc/resultados.md`

Os números oficiais gravados em [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json) colocam o Jaccard puro (`lexico`) frente às demais abordagens implementadas no GasLab:

| Método | Acertos (Validação) | Macro-F1 (Validação) | Kappa (Validação) | Acertos (Teste) | Macro-F1 (Teste) | Kappa (Teste) |
|---|---:|---:|---:|---:|---:|---:|
| **`lexico` (Jaccard puro)** | **13 / 16** | **0,7818** | **0,7500** | **11 / 16** | **0,7238** | **0,6000** |
| `hash` (`EmbedderHash`) | 13 / 16 | 0,7818 | 0,7500 | 10 / 16 | 0,6042 | 0,5000 |
| `hibrido` (Jaccard + Hash + Domínio) | **14 / 16** | **0,8667** | **0,8333** | 12 / 16 | 0,7417 | 0,6667 |
| `word` (TF-IDF palavras + Reg. Logística) | 12 / 16 | 0,7619 | 0,6667 | **13 / 16** | **0,8056** | **0,7500** |
| `char_wb` (TF-IDF caracteres + Reg. Logística) | 12 / 16 | 0,7374 | 0,6667 | **13 / 16** | **0,8056** | **0,7500** |

Destaques objetivos dessa comparação externa:
- **Na validação**, o Jaccard puro (`13/16`, Macro-F1 `0,7818`, Kappa `0,75`) empatou com `hash` e **superou os dois classificadores supervisionados de ML** (`12/16`), ficando atrás apenas da busca híbrida (`14/16`) da qual o próprio Jaccard faz parte.
- **No teste**, o Jaccard puro (`11/16`, Macro-F1 `0,7238`, Kappa `0,60`) **superou o `EmbedderHash` isolado** (`10/16`, Macro-F1 `0,6042`, Kappa `0,50`) em todas as métricas, ficou 1 acerto abaixo do modo `hibrido` (`12/16`) e 2 acertos abaixo dos classificadores supervisionados (`13/16`), penalizado principalmente pelos dois casos de interseção zero (`REVER`) e pela sensibilidade morfológica.

### 4.3. Saídas Externas na Linha de Comando e nos Comparadores Locais

- **Terminal (`python busca.py "Qual a tolerância em centavos?"`):** devolve `EXTRATO | N04.2 | A tolerância é de um centavo, inclusive. Até esse limite em módulo, registre CONFERE. Acima, registre DIVERGE.` — resultado sustentado pelo modo `hibrido`, no qual o Jaccard contribui com `0,0714` para `N04.2` e garante consistência com o vocabulário de domínio.
- **Comparação local com limiar de evidência `0,12` ([saida/local_validacao.json](file:///F:/CURSOEMCURSO/GasLab/saida/local_validacao.json) e [saida/local_teste.json](file:///F:/CURSOEMCURSO/GasLab/saida/local_teste.json)):** ao passar o ranking híbrido (que contém o Jaccard) pelo crivo de atendimento real de `responder()`, o modo `extrato` apurou **12 acertos e 3 abstenções (`REVISAR`) na validação** e **12 acertos e 1 abstenção (`REVISAR`) no teste** (com `0` acionamentos de reserva), demonstrando como o limiar de evidência filtra consultas de pontuação lexical/vetorial baixa antes de citar uma norma ao usuário.

---

## 5. Síntese Final

Os resultados internos e externos do GasLab comprovam que o **Índice de Jaccard** cumpre com excelência seu papel duplo no projeto: como **linha de base lexical transparente**, supera o vetor `EmbedderHash` puro no conjunto de teste (`11/16` contra `10/16`) e os classificadores supervisionados na validação (`13/16` contra `12/16`), sem precisar de treinamento; e como **componente da busca híbrida**, ajuda a sustentar o melhor resultado da validação (`14/16`) devolvendo diretamente o trecho citável (`N04.2`). Ao mesmo tempo, o rastreamento interno expõe com clareza cirúrgica exatamente onde o Jaccard encontra seu teto — empates alfabéticos, singular/plural, flexões verbais, penalidade por comprimento do trecho e ausência de sinônimos —, justificando passo a passo a evolução do projeto para métodos híbridos, n-gramas de caracteres e futuras avaliações com embeddings semânticos densos.
