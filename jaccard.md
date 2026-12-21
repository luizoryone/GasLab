# Modelo de Abstração — Busca Lexical e Índice de Jaccard

Este documento constrói um **modelo de abstração completo** da busca lexical com Índice de Jaccard a partir do estudo explicativo do GasLab. O objetivo de abstrair um mecanismo não é apenas saber defini-lo, mas enxergar sua **estrutura matemática essencial**, as **decisões de simplificação** que ele toma (o que escolhe preservar e o que escolhe descartar), o seu comportamento concreto sobre dados reais e como exatamente a mesma ideia se transfere para outros domínios além da busca de texto.

---

## 1. A Essência da Abstração: O Que o Jaccard Realmente É

Quando retiramos todos os detalhes de implementação, o português e o contexto de faturas de gás, a busca lexical por Jaccard reduz-se a uma única ideia abstrata:

> **Projetar dois objetos complexos e ruidosos em dois conjuntos finitos de símbolos canônicos e medir qual fração do universo combinado desses dois conjuntos é compartilhada por ambos.**

Em termos formais, o processo inteiro decompõe-se em duas transformações puras:

1. **Função de Projeção Canônica ($P$):** transforma qualquer entrada bruta (uma frase humana ou um trecho de norma) em um **conjunto finito de elementos padronizados** ($A = P(\text{consulta})$ e $B = P(\text{documento})$), eliminando variações superficiais irrelevantes para a comparação.
2. **Operador de Similaridade de Jaccard ($J$):** recebe dois conjuntos $A$ e $B$ e produz um número real no intervalo fechado $[0, 1]$:

$$J(A, B) = \frac{|A \cap B|}{|A \cup B|}$$

Onde $|A \cap B|$ é a cardinalidade da **interseção** (quantos elementos únicos aparecem simultaneamente em $A$ e em $B$) e $|A \cup B|$ é a cardinalidade da **união** (quantos elementos únicos existem ao juntar $A$ e $B$ sem repetir duplicatas).

---

## 2. Arquitetura em Camadas do Modelo de Abstração

Toda abstração funciona como um funil progressivo de simplificação: a cada camada, a informação perde detalhes de superfície para ganhar comparabilidade matemática.

```mermaid
flowchart TD
    E["Camada 1 · Entrada Bruta<br/>Texto humano com acentos, maiúsculas, pontuação e conectivos"]
    --> N["Camada 2 · Projeção Canônica (Normalização)<br/>Minúsculas · Remoção de acentos · Tokenização · Filtro de stopwords"]
    --> C["Camada 3 · Representação em Conjunto (Set)<br/>Lista reduzida a elementos únicos sem ordem e sem contagem"]
    --> O["Camada 4 · Operador de Jaccard<br/>Razão entre Interseção e União dos conjuntos"]
    --> R["Camada 5 · Escala de Decisão [0, 1]<br/>Ordenação relativa dos candidatos por sobreposição proporcional"]
```

Cada camada cumpre uma função lógica insubstituível:

- **Camada 1 (Entrada Bruta):** é o mundo real com alta variabilidade superficial. Duas pessoas podem escrever `"Qual a tolerância?"`, `"tolerancia"` ou `"TOLERÂNCIA!!!"` querendo dizer exatamente a mesma coisa.
- **Camada 2 (Projeção Canônica):** define as **regras de equivalência** do sistema. Ao dobrar maiúsculas em minúsculas, remover acentos (decomposição Unicode para caracteres básicos), separar tokens alfanuméricos e eliminar palavras funcionais (*stopwords*), o modelo declara formalmente: *"estas diferenças não alteram o núcleo temático da comparação"*.
- **Camada 3 (Representação em Conjunto):** realiza o salto abstrato decisivo. Uma frase deixa de ser uma sequência narrativa com gramática e passa a ser um **saco sem repetições** (*conjunto matemático*). A partir daqui, o sistema só enxerga presença ou ausência de cada termo canônico.
- **Camada 4 (Operador de Jaccard):** compara dois conjuntos de maneira **auto-normalizada pelo tamanho**. Se medíssemos apenas a interseção $|A \cap B|$, um documento imenso venceria quase sempre apenas por conter mais palavras. Dividir pela união $|A \cup B|$ impõe disciplina: cada palavra extra que não coincide aumenta o denominador e dilui a nota.
- **Camada 5 (Escala de Decisão):** transforma a comparação geométrica de conjuntos em uma pontuação contínua entre `0` (disjunção total: nenhum termo comum) e `1` (identidade de vocabulário: exatamente os mesmos termos relevantes), permitindo ordenar múltiplos candidatos de forma determinística e transparente.

---

## 3. Modelo Mental Visual: As Duas Caixas de Etiquetas

Uma maneira imediata de reter essa abstração na memória é a analogia das **duas caixas de etiquetas**:

Imagine que você lê a pergunta do usuário e escreve cada palavra importante (limpa, sem acento e em minúscula) em uma etiqueta adesiva, jogando fora etiquetas repetidas e palavras vazias como "de", "para", "qual" e "como". Você coloca essas etiquetas na **Caixa A**. Faz o mesmo para uma regra da norma e coloca suas etiquetas na **Caixa B**.

Agora despeje mentalmente as etiquetas sobre uma mesa formando um diagrama de Venn:

- Coloque no **centro** (interseção) apenas as etiquetas que existem com grafia idêntica nas duas caixas.
- Conte todas as etiquetas **distintas** que ficaram sobre a mesa inteira (centro + lado só de A + lado só de B) — essa é a união.
- O Índice de Jaccard é simplesmente a resposta à pergunta: **"Que fração da mesa inteira está ocupada pelo centro compartilhado?"**

---

## 4. Rastreamento Real no GasLab: O Modelo em Ação e Seu Ponto Cego

Aplicar o modelo abstrato a um caso real do GasLab torna visível tanto a sua clareza quanto o seu limite estrutural. Considere a pergunta clássica do laboratório:

> *"Qual a tolerância em centavos?"*

**Etapa 1 — Projeção Canônica da Pergunta ($A$):**
Após converter para minúsculas, remover o acento de `"tolerância"` e descartar as palavras funcionais (`"qual"`, `"a"`, `"em"`), restam exatamente dois elementos no conjunto da consulta:

$$A = \{\text{tolerancia},\ \text{centavos}\} \quad (|A| = 2)$$

**Etapa 2 — Comparação com o Trecho `N04.2` (título + item):**
Texto bruto: *"Conferência e revisão — A tolerância é de um centavo, inclusive. Até esse limite em módulo, registre CONFERE. Acima, registre DIVERGE."*
Após a mesma projeção canônica (note que `"é"` sem acento vira `"e"`, que entra na lista de *stopwords* e é descartado, e `"registre"` aparece duas vezes mas conta apenas uma vez no conjunto), obtém-se:

$$B_{\text{N04.2}} = \{\text{conferencia}, \text{revisao}, \text{tolerancia}, \text{centavo}, \text{inclusive}, \text{ate}, \text{esse}, \text{limite}, \text{modulo}, \text{registre}, \text{confere}, \text{acima}, \text{diverge}\} \quad (|B_{\text{N04.2}}| = 13)$$

Agora observe o fenômeno revelador da abstração lexical:
- `"tolerancia"` coincide exatamente.
- `"centavos"` (plural, em $A$) **não coincide** com `"centavo"` (singular, em $B_{\text{N04.2}}$), porque o modelo compara igualdade exata de símbolos!
- Portanto, $|A \cap B_{\text{N04.2}}| = 1$ e $|A \cup B_{\text{N04.2}}| = 13 + 1 = 14$.
- Resultado: $J(A, B_{\text{N04.2}}) = \frac{1}{14} \approx 0{,}0714$.

**Etapa 3 — Comparação com o Trecho `N03.3` (título + item):**
Texto bruto: *"Parcela fixa e total — Calcule em centavos inteiros. O valor cobrado é não negativo e tem duas casas decimais."*
Após a projeção canônica, obtêm-se 14 termos únicos, incluindo `"centavos"` (no plural), mas sem `"tolerancia"`:
- $|A \cap B_{\text{N03.3}}| = 1$ (apenas `"centavos"`).
- $|A \cup B_{\text{N03.3}}| = 14 + 1 = 15$.
- Resultado: $J(A, B_{\text{N03.3}}) = \frac{1}{15} \approx 0{,}0667$.

**O que esse rastreamento prova sobre o modelo de abstração?**
No GasLab, `N04.2` venceu `N03.3` na busca puramente lexical por uma margem mínima (`0,0714` contra `0,0667`), e não porque reconheceu "tolerância em centavos" como um conceito conjunto — mas apenas porque ambos empataram com 1 palavra em comum (`"tolerancia"` versus `"centavos"`) e o trecho `N04.2` tinha uma palavra única a menos no denominador (`14` contra `15`). Esse único cálculo explica por que a busca lexical pura é tão fácil de auditar e, ao mesmo tempo, tão sensível a singular/plural e ao tamanho dos textos.

---

## 5. O Contrato da Abstração: O Que Ela Preserva vs. O Que Ela Descarta

Todo modelo de abstração é definido tanto pelo que enxerga quanto pelo que ignora deliberadamente. Dominar o Jaccard significa conhecer exatamente suas **invariâncias** (aquilo que não muda a nota) e seus **pontos cegos** (o custo dessas simplificações).

**O que o modelo preserva:**
- **Coincidência exata de forma canônica:** se a mesma palavra-chave aparecer nos dois lados, há sinal direto e 100% explicável.
- **Proporcionalidade ao tamanho combinado:** penaliza textos longos cheios de vocabulário não relacionado, mantendo a nota limitada entre `0` e `1`.
- **Simetria absoluta:** $J(A, B) = J(B, A)$ — a similaridade da pergunta com a norma é idêntica à da norma com a pergunta.
- **Determinismo e transparência total:** não depende de treinamento, pesos ocultos nem aleatoriedade; qualquer humano pode conferir a conta em papel.

**O que o modelo descarta intencionalmente (e onde ele falha):**
- **Ordem sintática:** *"leitura atual menos anterior"* e *"leitura anterior menos atual"* geram exatamente o mesmo conjunto e têm Jaccard igual a `1`, mesmo dizendo o oposto matemático.
- **Frequência (multiplicidade):** um termo técnico que aparece cinco vezes no documento pesa exatamente o mesmo que um termo citado uma única vez, pois conjuntos eliminam duplicatas.
- **Raridade informativa (importância do termo):** uma palavra extremamente específica como `"disponibilidade"` tem o exato mesmo peso de uma palavra genérica do domínio como `"valor"` ou `"calculo"`.
- **Variação morfológica:** singular/plural (`"centavo"` vs. `"centavos"`) e conjugações verbais (`"consumir"` vs. `"consumo"`) são tratados como símbolos totalmente disjuntos.
- **Semântica e sinônimos:** ideias equivalentes expressas com palavras diferentes (`"taxa fixa"` vs. `"tarifa de disponibilidade"`, ou `"medidor voltou atrás"` vs. `"regressão"`) produzem interseção zero.

---

## 6. Generalização: O Mesmo Modelo em Outros Domínios da Computação e da IA

A força de uma boa abstração está em reconhecer que o Índice de Jaccard **não é uma técnica exclusiva de texto**. Sempre que um problema puder ser mapeado para "dois conjuntos finitos ou duas regiões mensuráveis", a exata mesma fórmula reaparece com nomes diferentes:

- **Visão Computacional (Detecção de Objetos — IoU):** a métrica *Intersection over Union* (IoU), usada para avaliar se uma rede neural desenhou uma caixa delimitadora (*bounding box*) no lugar certo de uma imagem, é literalmente o Índice de Jaccard aplicado a conjuntos de pixels (área de sobreposição dividida pela área total combinada).
- **Sistemas de Recomendação e Catálogos:** comparar filmes por seus conjuntos de gêneros, produtos por conjuntos de atributos ou usuários pelos conjuntos de itens curtidos usa Jaccard diretamente para medir afinidade sem precisar de modelos complexos.
- **Detecção de Plágio e Deduplicação em Larga Escala:** quando se quebra cada texto em conjuntos de fatias contínuas de caracteres ou palavras (*shingles*), o Jaccard mede quão quase-duplicados são dois documentos (base matemática do algoritmo *MinHash*).
- **Segurança, Governança e Bioinformática:** comparar perfis de permissão entre dois usuários (quantas permissões compartilham sobre o total combinado) ou comparar sequências genéticas reduzidas a conjuntos de subsequências (*k-mers*) utiliza a mesma razão interseção sobre união.

---

## 7. Escada de Evolução: Quando Manter o Jaccard e Quando Trocar de Abstração

No desenho de sistemas de IA, o modelo de abstração do Jaccard ocupa o **primeiro degrau obrigatório** — a linha de base transparente contra a qual toda complexidade adicional deve se justificar:

1. **Fique no Jaccard** quando o vocabulário for técnico, padronizado e enxuto, quando a explicabilidade exata palavra por palavra for prioritária, quando não houver dados rotulados para treino ou quando você precisar de uma referência rápida (*baseline*) com custo computacional quase nulo.
2. **Evolua para n-gramas de caracteres ou lematização** quando o principal gargalo detectado nos erros for morfológico (como `"centavo"` versus `"centavos"` ou `"consumir"` versus `"consumo"`).
3. **Evolua para TF-IDF ou BM25** quando o gargalo for dar mais peso a termos raros e repetidos em vez de tratar todas as palavras do conjunto com peso igual.
4. **Evolua para Embeddings Semânticos Neurais (ou Busca Híbrida)** quando o gargalo real for distância de vocabulário (sinônimos, linguagem coloquial e paráfrases), mantendo o sinal lexical em paralelo para não perder correspondências exatas de códigos, números e termos técnicos.
