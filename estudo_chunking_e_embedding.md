# Estudo Didático de Conceitos Singulares: Chunking e Embedding de Ponta a Ponta

Este documento é um estudo aprofundado e didático sobre dois dos pilares mais importantes da Engenharia de IA moderna e de sistemas de busca/RAG: **Chunking** (como recortar conhecimento em unidades recuperáveis) e **Embedding** (como traduzir texto em geometria vetorial). Para que cada fórmula, abstração e projeção de resultado seja acompanhada integralmente — sem perder o fio da meada em bases gigantescas — trabalhamos com o **mínimo possível de entradas reais do GasLab**:

- **Documento único de entrada (Norma `N02` — *Faixas progressivas*):**
  - Título: *"Faixas progressivas"*
  - Item 1 (`N02.1`): *"A primeira faixa cobre os primeiros 10 m³ a R$ 3,00 por m³."*
  - Item 2 (`N02.2`): *"A segunda faixa cobre somente o excedente de 10 até 20 m³ a R$ 4,00 por m³."*
  - Item 3 (`N02.3`): *"A terceira faixa cobra R$ 5,00 por m³ apenas sobre a parcela acima de 20 m³. Some as parcelas."*
- **Três micro-consultas de teste (em ordem crescente de dificuldade):**
  1. **Consulta Literal (`Q1`):** *"Qual o valor na terceira faixa?"* (retirada da validação do GasLab; compartilha `"terceira"` e `"faixa"`).
  2. **Consulta Semi-Paráfrase (`Q2`):** *"Quanto vale a parcela acima de vinte?"* (retirada do treino do GasLab; troca `"20"` por `"vinte"`).
  3. **Consulta Paráfrase Pura (`Q3`):** *"Quanto pago pelo excesso de consumo?"* (cenário adverso sem vocabulário exato de `N02.3`, mas semanticamente próximo de excedente/faixa superior).

---

## Visão Integrada: Como Chunking e Embedding Formam uma Única Ponte

```mermaid
flowchart LR
    DOC["1. Documento Bruto (Norma N02)"] --> CHK["2. Chunking (Recorte em Blocos Autossuficientes)"]
    CHK --> EMB["3. Embedding (Projecao em Vetores Numericos em R^d)"]
    EMB --> IDX["4. Espaco Vetorial (Exaustivo ou Indice ANN)"]
    Q["Consulta do Usuario (Q1, Q2, Q3)"] --> EMBQ["Mesmo Embedding"]
    EMBQ --> CMP["5. Comparacao Geometrica (Cosseno / Produto Escalar / L2)"]
    IDX --> CMP
    CMP --> RK["6. Ranking Top-k, Limiar de Abstencao e Uso no RAG"]
```

**Abstração central:** o **Chunking** define *qual pedaço de realidade* terá direito a existir como unidade de busca; o **Embedding** define *onde esse pedaço mora no espaço matemático*; e a **Métrica de Comparação** define *como medimos proximidade* entre o ponto da pergunta e os pontos dos pedaços. Se o chunking cortar errado, nem o melhor embedding do mundo salva a resposta; se o embedding não capturar o tipo de semelhança necessário, nem o melhor chunking será encontrado.

---

## PARTE I — CHUNKING: A Arte e a Engenharia de Fatiar Conhecimento

### 1. O Que É Chunking e o Dilema Fundamental (Granularidade vs. Contexto)

**Chunking** é o processo de dividir um documento em blocos menores (*chunks*) antes de indexá-lo. Ele existe por dois motivos técnicos e um motivo cognitivo/matemático:
1. **Limite de janela e custo:** modelos de embedding e LLMs têm limites de tokens e custo crescente com o tamanho do texto.
2. **Diluição vetorial (o motivo mais importante):** um único vetor tem dimensão fixa (por exemplo, 384 ou 1024 números). Se você espremer um documento inteiro de 50 páginas dentro de um único vetor, todos os assuntos se misturam em uma "média cinzenta" e nenhuma pergunta específica fica próxima dele.
3. **Precisão de citação:** o usuário precisa da regra exata (`N02.3`), não do caderno tarifário inteiro.

Isso cria o **Dilema Fundamental do Chunking**:
- **Chunks pequenos demais (hiperfragmentação):** perdem contexto, separam condição de consequência e destroem o sentido lógico.
- **Chunks grandes demais (subfragmentação):** misturam assuntos distintos no mesmo vetor, diluem a pontuação de similaridade e enviam ruído desnecessário para o leitor ou para o LLM.

### 2. As Seis Técnicas de Chunking Aplicadas sobre a Mesma Entrada Mínima (`N02`)

Veja o que acontece com a nossa única norma `N02` sob cada estratégia clássica da engenharia de IA:

#### Técnica 1 — Tamanho Fixo por Caracteres ou Tokens (*Fixed-Size Chunking*)
Corta o texto cegamente a cada $L$ caracteres ou $T$ tokens, sem olhar pontuação nem significado.
- **Simulação em `N02.3` com corte fixo de 45 caracteres:**
  - *Chunk A:* `"A terceira faixa cobra R$ 5,00 por m³ apenas "`
  - *Chunk B:* `"sobre a parcela acima de 20 m³. Some as parce"`
- **Efeito desastroso (apontado em `doc/07.md`):** a pergunta *"Quanto custa acima de 20 m³?"* recupera o *Chunk B*, que **não contém o preço `R$ 5,00`**, enquanto o *Chunk A* tem o preço sem dizer qual volume ele cobra!
- **Quando usar:** apenas em dados homogêneos sem estrutura (logs brutos) ou como fallback final.

#### Técnica 2 — Janela Deslizante com Sobreposição (*Sliding Window / Overlap*)
Mantém o corte por tamanho $L$, mas repete os últimos $O$ caracteres/tokens do bloco anterior no início do próximo (ex.: $L = 60$, sobreposição $O = 20$, passo $S = L - O = 40$).
- **Simulação em `N02.3`:**
  - *Chunk A:* `"A terceira faixa cobra R$ 5,00 por m³ apenas sobre a parcela"`
  - *Chunk B:* `"R$ 5,00 por m³ apenas sobre a parcela acima de 20 m³. Some as parcelas."`
- **Vantagem e custo:** o *overlap* evita que uma informação na borda seja decepada, mas aumenta o volume do índice (cerca de $\frac{L}{L-O}$ vezes mais blocos) e pode retornar dois chunks quase duplicados ocupando duas vagas do Top-3.

#### Técnica 3 — Corte Recursivo por Separadores (*Recursive Character Splitting*)
Tenta quebrar o documento respeitando uma hierarquia de fronteiras naturais: primeiro por seção (`\n\n`), depois por quebra de linha (`\n`), depois por ponto final (`. `), depois por espaço (` `). Só desce para o separador mais fino se o bloco ainda exceder o limite máximo $L$.
- **Simulação em `N02`:** preserva naturalmente cada item completo como uma frase inteira, evitando rasgar `"R$ 5,00"` de `"acima de 20 m³"`.
- **Onde brilha:** padrão de mercado robusto para textos corridos (artigos, contratos, manuais).

#### Técnica 4 — Chunking Estrutural com Injeção de Contexto (*Structural Chunking + Context Prefixing*) — **A Técnica do GasLab!**
Respeita explicitamente a árvore estrutural do documento (no GasLab, cada item da lista `itens` de [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json) já foi redigido como um **trecho autossuficiente** contendo condição + consequência) e **injeta o cabeçalho hierárquico** (`titulo`) no início de cada bloco antes da vetorização:
- `N02.1`: `"Faixas progressivas " + "A primeira faixa cobre os primeiros 10 m³ a R$ 3,00 por m³."` (79 caracteres, 12 tokens)
- `N02.2`: `"Faixas progressivas " + "A segunda faixa cobre somente o excedente de 10 até 20 m³ a R$ 4,00 por m³."` (95 caracteres, 15 tokens)
- `N02.3`: `"Faixas progressivas " + "A terceira faixa cobra R$ 5,00 por m³ apenas sobre a parcela acima de 20 m³. Some as parcelas."` (114 caracteres, 17 tokens)
- **Por que a injeção do título é genial?** Sem o título `"Faixas progressivas"`, nenhum dos três itens conteria a palavra `"progressivas"`. Injetar o contexto pai em cada filho garante que a pergunta *"Como funcionam as faixas progressivas?"* encontre os itens de `N02` mesmo com chunks pequenos!

#### Técnica 5 — Chunking Semântico (*Semantic Chunking*)
Calcula embeddings de cada frase individual e mede a similaridade de cosseno entre a frase $i$ e a frase $i+1$. Sempre que a similaridade cai abruptamente abaixo de um percentil (mudança de tópico), abre-se um novo chunk.
- **Simulação em `N02` + `N03`:** frases sobre faixas de m³ permanecem próximas entre si, enquanto a transição para `"tarifa fixa de disponibilidade de R$ 8,00"` gera uma queda brusca de similaridade, criando a fronteira automaticamente mesmo sem marcação estrutural.
- **Custo:** exige rodar o modelo de embedding sobre todas as frases já na fase de ingestão.

#### Técnica 6 — Recuperação Pai-Filho (*Parent-Child* / *Small-to-Big*)
Indexa **chunks pequenos (filhos)** para maximizar a nitidez do vetor na busca (ex.: `N02.3`), mas quando o filho é recuperado, entrega ao LLM o **bloco pai expandido** (ex.: toda a norma `N02`, incluindo o `exemplo` resolvido de 25 m³).
- **Por que usar:** resolve o dilema Granularidade vs. Contexto — busca com precisão cirúrgica e responde com visão completa.

### 3. Projeção Comparativa das Estratégias de Chunking em `N02`

| Estratégia de Chunking | Blocos Gerados em `N02` | Preserva Condição + Preço? | Diluição Vetorial | Risco Principal |
|---|---|---|---|---|
| **Documento inteiro (sem chunking)** | 1 bloco (`N02` inteira) | Sim | Alta (mistura as 3 faixas) | Baixa especificidade na citação |
| **Tamanho fixo (45 chars)** | ~5 blocos cortados | **Não** (quebra `R$ 5,00` / `20 m³`) | Baixa | Resposta incorreta ou incompleta |
| **Janela deslizante com overlap** | ~6 blocos sobrepostos | Parcialmente | Baixa | Redundância ocupando vagas do Top-3 |
| **Estrutural + Prefixo (GasLab)** | 3 blocos (`N02.1`, `N02.2`, `N02.3`) | **Sim (100%)** | **Mínima** | Exige documentos bem estruturados |
| **Pai-Filho (*Small-to-Big*)** | 3 filhos no índice + 1 pai completo | **Sim + Exemplo** | **Mínima na busca** | Maior uso de tokens no contexto final |

---

## PARTE II — EMBEDDING: Traduzindo Texto em Geometria Vetorial

### 1. O Que É Embedding (Abstração Geométrica Fundamental)

Um computador não entende palavras — ele só manipula números. Um **embedding** é uma função matemática $E$ que mapeia um objeto simbólico (uma palavra, um chunk ou uma imagem) para um **vetor numérico em um espaço de $d$ dimensões**:

$$E: \text{Texto} \longrightarrow \mathbb{R}^d, \qquad E(\text{texto}) = (v_1, v_2, \dots, v_d)$$

A grande abstração por trás de qualquer embedding é a **Hipótese Geométrica**: transformar uma pergunta linguística difícil (*"este trecho responde a esta pergunta?"*) em uma pergunta geométrica elementar (*"qual seta no espaço $\mathbb{R}^d$ aponta na direção mais parecida com a seta da pergunta?"*).

### 2. As Quatro Famílias de Embedding Comparadas na Mesma Entrada (`N02`)

#### Família 1 — Bag-of-Words / One-Hot (Embedding Esparso de Contagem Pura)
Cada palavra distinta do vocabulário global ganha uma coordenada própria ($d = |V|$). Se o vocabulário tem 50 palavras, o vetor tem 50 posições quase todas zeradas (*vetor esparso*), marcando quantas vezes cada palavra apareceu no chunk.
- **Vantagem:** 100% transparente e sem colisões.
- **Limite:** todas as palavras diferentes formam ângulos de $90^\circ$ (ortogonais) entre si — `"20"` e `"vinte"` têm similaridade exatamente zero; além disso, o tamanho do vetor cresce indefinidamente com o vocabulário e palavras comuns pesam igual a palavras raras.

#### Família 2 — TF-IDF (Embedding Esparso Ponderado por Raridade — usado em `avaliar.py`)
Mantém a transparência do vocabulário explícito, mas substitui a contagem bruta por um peso que premia palavras frequentes no chunk e raras na coleção inteira:

$$\text{TF-IDF}(t, d) = \text{tf}(t, d) \times \left(\ln\frac{1 + N}{1 + \text{df}(t)} + 1\right), \qquad \hat{v} = \frac{v}{\|v\|_2}$$

Onde $N$ é o número total de documentos/chunks, $\text{tf}(t, d)$ é a frequência do termo $t$ no chunk $d$ e $\text{df}(t)$ é em quantos chunks o termo $t$ aparece.
- **Aplicação direta na nossa `N02` ($N = 3$ chunks):**
  - A palavra `"faixa"` aparece nos 3 chunks ($\text{df} = 3$): $\text{idf} = \ln\frac{4}{4} + 1 = \mathbf{1{,}000}$ (peso mínimo!).
  - A palavra `"terceira"` aparece apenas em `N02.3` ($\text{df} = 1$): $\text{idf} = \ln\frac{4}{2} + 1 = \ln(2) + 1 \approx \mathbf{1{,}693}$ (69% mais peso!).
- **Resultado conceitual:** o TF-IDF descobre automaticamente que `"terceira"` discrimina `N02.3` muito melhor do que `"faixas"` ou `"progressivas"`, mesmo sem ninguém programar regras manuais.

#### Família 3 — Feature Hashing (`EmbedderHash` — usado em `busca.py`)
Para eliminar a necessidade de manter uma tabela de vocabulário de tamanho variável, fixa-se antecipadamente a dimensão $n$ (no GasLab, $n = 384$) e mapeia-se cada token $w$ diretamente para uma coordenada via função hash determinística **BLAKE2b**:

$$\text{pos}(w) = \text{int}\big(\text{BLAKE2b}_{8\text{ bytes}}(w)\big) \bmod n, \qquad v_{\text{pos}(w)} \leftarrow v_{\text{pos}(w)} + 1, \qquad \hat{v} = \frac{v}{\sqrt{\sum_{i=0}^{n-1} v_i^2}}$$

**Demonstração Integral em 3 Escalas de Dimensão sobre `Q1` (*"Qual o valor na terceira faixa?"*) e `N02`:**

Tokens de `Q1`: `['valor', 'terceira', 'faixa']` (3 termos).
Tokens de `N02.3` (17 termos): `['faixas', 'progressivas', 'terceira', 'faixa', 'cobra', 'r', '5', '00', 'm', 'apenas', 'sobre', 'parcela', 'acima', '20', 'm', 'some', 'parcelas']`.

1. **Escala Degenerada ($n = 1$ dimensão — colisão total):**
   Todas as palavras caem na única posição `0`.
   - `Q1`: vetor bruto `[3]`, norma $\|v\|_2 = 3$, vetor unitário $\hat{q} = [1{,}0]$.
   - `N02.1`, `N02.2`, `N02.3`: vetores brutos `[12]`, `[15]`, `[17]` $\rightarrow$ todos viram vetor unitário $[1{,}0]$.
   - **Projeção resultante:** $\cos(Q1, \text{N02.1}) = \cos(Q1, \text{N02.2}) = \cos(Q1, \text{N02.3}) = \mathbf{1{,}0000}$. O espaço colapsou e perdeu 100% da capacidade de distinguir chunks.

2. **Escala Didática de Bolso ($n = 8$ dimensões — todas as 8 coordenadas visíveis!):**
   Usando exatamente o `BLAKE2b % 8` do GasLab:
   - `Q1`: `'valor' -> 2`, `'terceira' -> 1`, `'faixa' -> 3`.
     - Vetor bruto: $q = [0,\ 1,\ 1,\ 1,\ 0,\ 0,\ 0,\ 0]$.
     - Norma L2: $\|q\|_2 = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3} \approx 1{,}7321$.
     - Vetor unitário: $\hat{q} = [0{,}000,\ 0{,}577,\ 0{,}577,\ 0{,}577,\ 0{,}000,\ 0{,}000,\ 0{,}000,\ 0{,}000]$.
   - `N02.3`: vetor bruto $v_{\text{N02.3}} = [2,\ 4,\ 2,\ 1,\ 2,\ 0,\ 1,\ 5]$.
     - Norma L2: $\|v\|_2 = \sqrt{4 + 16 + 4 + 1 + 4 + 0 + 1 + 25} = \sqrt{55} \approx 7{,}4162$.
     - Vetor unitário: $\hat{v}_{\text{N02.3}} = [0{,}270,\ 0{,}539,\ 0{,}270,\ 0{,}135,\ 0{,}270,\ 0{,}000,\ 0{,}135,\ 0{,}674]$.
   - **Produto escalar unitário (Cosseno) passo a passo:**
     $$\cos(\hat{q}, \hat{v}_{\text{N02.3}}) = (0{,}577 \times 0{,}539) + (0{,}577 \times 0{,}270) + (0{,}577 \times 0{,}135) = 0{,}311 + 0{,}156 + 0{,}078 = \mathbf{0{,}5449}$$
   - Ranking em $n = 8$: `N02.3 = 0,5449` $>$ `N02.1 = 0,4216` $>$ `N02.2 = 0,3797` (já separa o vencedor, mas com notas infladas por muitas colisões em apenas 8 compartimentos).

3. **Escala Real do GasLab ($n = 384$ dimensões):**
   Com 384 compartimentos, as colisões caem drasticamente e as projeções reais de `Q1` e `Q2` sobre `N02` ficam:
   - **`Q1` (*"Qual o valor na terceira faixa?"*):** `N02.3` = **0,2649** (`raw_dot = 2`: `'terceira'` + `'faixa'`) $>$ `N02.1` = `0,1543` (`raw_dot = 1`: `'faixa'`) $>$ `N02.2` = `0,1400` (`raw_dot = 1`: `'faixa'`).
   - **`Q2` (*"Quanto vale a parcela acima de vinte?"*):** `N02.3` = **0,2294** (`raw_dot = 2`: `'parcela'` + `'acima'`, pois `'vinte'` não casa com `'20'`) $>$ `N02.1` = `0,1336` (`raw_dot = 1` por colisão acidental!) $>$ `N02.2` = `0,0000`.
   - **`Q3` (*"Quanto pago pelo excesso de consumo?"*):** nenhuma palavra de `Q3` existe literalmente em `N02.3` $\rightarrow$ similaridade zero (ou apenas ruído de colisão). **Esse é o limite estrutural de embeddings não-neurais.**

#### Família 4 — Embeddings Semânticos Densos Neurais (ex.: `bge-m3`, Transformers — enunciado no GasLab)
Diferentemente de BoW, TF-IDF e `EmbedderHash`, um **embedding semântico neural** é produzido por uma rede neural Transformer treinada por **aprendizado contrastivo** sobre milhões de pares de textos (perguntas + respostas verdadeiras puxadas para perto; respostas irrelevantes empurradas para longe). Em vez de zeros esparsos, **todas** as $d$ coordenadas (ex.: $d = 1024$ no `bge-m3`) recebem números reais contínuos que codificam eixos latentes de significado.

**Projeção Conceitual Didática em 3 Dimensões Interpretáveis ($\mathbb{R}^3$):**
Para visualizar como a geometria densa resolve `Q2` e `Q3`, imagine um espaço semântico comprimido em 3 eixos conceituais — *(Eixo 1: Tarifa/Preço, Eixo 2: Excedente/Faixa Alta, Eixo 3: Consumo/Volume)* — com vetores unitários:
- `N02.1` (1ª faixa, base): $(0{,}70,\ 0{,}10,\ 0{,}71)$
- `N02.3` (3ª faixa, acima de 20 m³): $(0{,}60,\ \mathbf{0{,}75},\ 0{,}28)$
- `Q3` (*"Quanto pago pelo excesso de consumo?"*): $(0{,}62,\ \mathbf{0{,}72},\ 0{,}31)$
- **Produto escalar no espaço semântico:** $(0{,}60 \times 0{,}62) + (0{,}75 \times 0{,}72) + (0{,}28 \times 0{,}31) = 0{,}372 + 0{,}540 + 0{,}087 = \mathbf{0{,}999}$! Mesmo sem compartilhar uma única palavra exata com `N02.3`, `"pago"` ativa o eixo *Tarifa* e `"excesso"` ativa o eixo *Excedente*, colocando `Q3` ao lado de `N02.3`.

> **Atenção Conceitual Vital (`EmbedderHash` vs. `embeddedHash`):** no GasLab, `EmbedderHash` é um **embedding aproximado** criado para preservar proximidade entre textos parecidos; `embeddedHash` (`SHA-256`) é um **resumo criptográfico** criado para o oposto — destruir qualquer proximidade (efeito avalanche) para detectar adulteração de 1 único byte.

---

## PARTE III — Fórmulas de Comparação de Projeções e Relações Geométricas

Depois que chunks e perguntas viram vetores em $\mathbb{R}^d$, o sistema precisa compará-los. Abaixo estão todas as fórmulas fundamentais e **como elas se conectam matematicamente**:

### 1. Norma Euclidiana ($L_2$) e Normalização Unitária

$$\|v\|_2 = \sqrt{\sum_{i=1}^{d} v_i^2}, \qquad \hat{v} = \frac{v}{\|v\|_2} \quad (\text{garante } \|\hat{v}\|_2 = 1)$$

- **Para que serve:** elimina a distorção causada pelo tamanho do texto (um chunk com 50 palavras não esmaga um chunk com 10 palavras). Geometricamente, projeta todos os pontos sobre a superfície de uma mesma hiperesfera de raio 1.

### 2. Produto Escalar (*Dot Product*)

$$u \cdot v = \sum_{i=1}^{d} u_i v_i = \|u\|_2 \|v\|_2 \cos(\theta)$$

- **Quando usar:** quando vetores já estão normalizados ($\|u\|_2 = \|v\|_2 = 1$), o produto escalar é **identicamente igual ao cosseno** e é a operação mais rápida em hardware (multiplicação e soma vetorial — exatamente o que `busca.py` faz com `sum(u*v for u,v in zip(x,y))`). Sem normalização, favorece vetores de maior magnitude.

### 3. Similaridade de Cosseno e Distância de Cosseno

$$\cos(\theta) = \frac{u \cdot v}{\|u\|_2 \|v\|_2}, \qquad d_{\cos}(u, v) = 1 - \cos(\theta)$$

- **Escala:** $\cos(\theta) \in [-1, 1]$ em embeddings neurais densos (ou $[0, 1]$ em vetores não negativos como `EmbedderHash` e `TF-IDF`). Quanto mais próximo de `1`, menor o ângulo $\theta$ entre as setas e maior a similaridade. $d_{\cos} = 0$ indica direção idêntica; $d_{\cos} = 1$ indica ortogonalidade ($90^\circ$).

### 4. Distância Euclidiana ($L_2$) e a Identidade Geométrica Fundamental

$$d_{L_2}(u, v) = \|u - v\|_2 = \sqrt{\sum_{i=1}^{d} (u_i - v_i)^2}$$

Quando os vetores são **normalizados L2** ($\|\hat{u}\|_2 = \|\hat{v}\|_2 = 1$), ocorre uma identidade matemática poderosa:

$$d_{L_2}(\hat{u}, \hat{v})^2 = \|\hat{u}\|_2^2 + \|\hat{v}\|_2^2 - 2(\hat{u} \cdot \hat{v}) = 1 + 1 - 2\cos(\theta) \implies d_{L_2}(\hat{u}, \hat{v}) = \sqrt{2 - 2\cos(\theta)}$$

**Comprovação numérica exata com a nossa Gota `Q1` vs. `N02` ($n = 384$):**

| Par Comparado | Produto Escalar Unitário ($\cos\theta$) | Distância de Cosseno ($1 - \cos\theta$) | Distância Euclidiana $d_{L_2}$ | Conferência $\sqrt{2 - 2\cos\theta}$ | Posto no Ranking |
|---|---:|---:|---:|---:|---:|
| `Q1` vs. **`N02.3`** | **0,2649** (maior) | **0,7351** (menor) | **1,2125** (menor) | **1,2125** | **1º lugar** |
| `Q1` vs. `N02.1` | 0,1543 | 0,8457 | 1,3005 | 1,3005 | 2º lugar |
| `Q1` vs. `N02.2` | 0,1400 | 0,8600 | 1,3115 | 1,3115 | 3º lugar |

**Conclusão matemática essencial:** sobre vetores normalizados L2, **maximizar o produto escalar, maximizar o cosseno, minimizar a distância de cosseno ou minimizar a distância Euclidiana produzem rigorosamente o mesmo ranking**.

### 5. Distância de Manhattan ($L_1$) e Contraste com Jaccard

$$d_{L_1}(u, v) = \sum_{i=1}^{d} |u_i - v_i|, \qquad J(A, B) = \frac{|A \cap B|}{|A \cup B|}$$

- **Manhattan ($L_1$):** soma das diferenças absolutas por coordenada; menos sensível a um único eixo extremo (*outlier*) do que $L_2$, mas menos comum em busca vetorial moderna do que cosseno/produto escalar.
- **Jaccard:** opera sobre **conjuntos binários** (presença/ausência), ignorando repetições e pesos contínuos — ideal como contraponto lexical ao cosseno vetorial.

---

## PARTE IV — Projeções de Resultado: Como Usar, Combinar e Comparar na Prática

### 1. Projeção de Desempenho nas Três Micro-Consultas (`Q1`, `Q2` e `Q3`)

| Consulta | Desafio | Jaccard (Lexical) | `EmbedderHash` 384D | TF-IDF (Esparso) | Embedding Neural (`bge-m3`) | Híbrido (BM25/Lex + Denso) |
|---|---|---|---|---|---|---|
| **`Q1`** *"Qual o valor na terceira faixa?"* | Vocabulário direto (`terceira`, `faixa`) | Acerta `N02.3` (`2/17`) | Acerta `N02.3` (`0,2649`) | Acerta com folga (IDF alto em `terceira`) | Acerta com alta margem | **Acerta com máxima robustez** |
| **`Q2`** *"Quanto vale a parcela acima de vinte?"* | Troca `"20"` por `"vinte"` | Acerta por `parcela` + `acima`, ignora `vinte` | Acerta (`0,2294`), mas sofre colisão com `N02.1` | Acerta por `parcela` + `acima`, ignora `vinte` | **Reconhece `"vinte" ≈ "20"`** e eleva margem | **Acerta com folga** |
| **`Q3`** *"Quanto pago pelo excesso de consumo?"* | Paráfrase pura (sem palavras exatas) | **Falha** (interseção 0 $\rightarrow$ `REVER`) | **Falha** (0 ou ruído de colisão) | **Falha** (vetor nulo no vocabulário) | **Acerta** (aproxima `excesso ≈ excedente`) | **Acerta via ramo denso** |

### 2. Como as Projeções São Usadas em Produção (Três Decisões de Engenharia)

1. **Busca Exaustiva vs. Busca Aproximada (ANN):**
   - Com 12 chunks (como no GasLab), a busca **exaustiva** (comparar a consulta contra todos os 12 vetores em memória) leva microssegundos e tem 100% de exatidão matemática.
   - Com milhões de chunks, usa-se um banco vetorial com índices **ANN (*Approximate Nearest Neighbors*)**, como **HNSW** (grafo navegável hierárquico) ou **IVF** (partições por centróides), trocando uma fração mínima de exatidão por buscas em milissegundos.
2. **Fusão de Rankings Híbrida (*Score Fusion* vs. *RRF*):**
   - No GasLab, a fusão usa média direta das notas $(\text{cosseno} + \text{jaccard})/2 + \text{bônus}$, o que exige cuidado porque as escalas de Jaccard e cosseno são diferentes.
   - Em sistemas híbridos de escala (BM25 + Embedding Denso), prefere-se a **Fusão de Postos Recíprocos (RRF — *Reciprocal Rank Fusion*)**, que independe da escala das pontuações originais:
     $$\text{RRF}(d) = \sum_{m \in \text{métodos}} \frac{1}{k + \text{posição}_m(d)} \quad (\text{tipicamente } k = 60)$$
3. **Calibração de Limiar e Diagnóstico Separado (Recuperação vs. Seleção vs. Chunking):**
   - Nunca interprete $\cos = 0{,}80$ como *"80% de chance de estar certo"*: a distribuição de cossenos depende do modelo e da dimensão. Limiares de abstenção (como `0,12` no GasLab) devem ser calibrados empiricamente sobre um conjunto de **validação** contendo perguntas válidas **e** perguntas fora de escopo.
   - Ao avaliar resultados em produção, meça separadamente:
     - **Recall@k** (ex.: *Recall@3*): a resposta correta entrou entre os $k$ melhores chunks? Se não entrou, o problema é **Chunking ou Embedding**.
     - **MRR (*Mean Reciprocal Rank*):** em qual posição média o chunk certo apareceu (`1/1`, `1/2`, `1/3`)? Se entrou em 2º ou 3º, um **Reranker (*Cross-Encoder*)** ou **LLM seletor** resolve.
     - **Suficiência do bloco:** se o chunk certo veio em 1º lugar mas ainda não respondeu completamente à pergunta, o problema é **tamanho ou fronteira do Chunking**.

---

## Síntese Didática Final

O estudo sobre a única norma `N02` revela toda a engrenagem de sistemas modernos de recuperação e RAG em escala reduzida:
- **Chunking** é a arquitetura da unidade de sentido: cortar com inteligência estrutural e injetar contexto pai (`"Faixas progressivas"`) impede que regras sejam mutiladas.
- **Embedding** é a escolha da lente matemática: *Bag-of-Words* e *TF-IDF* enxergam vocabulário exato e raridade; *Feature Hashing* (`EmbedderHash`) demonstra a mecânica vetorial L2 com dimensão fixa expondo colisões; e *Embeddings Semânticos Densos* (`bge-m3`) capturam significado mesmo quando o vocabulário muda por completo.
- **Comparação de projeções** (cosseno, produto escalar, distância L2 e RRF) transforma essa geometria em decisões auditáveis — sempre subordinadas a filtros de vigência, limiares de abstenção e métricas empíricas em dados inéditos.
