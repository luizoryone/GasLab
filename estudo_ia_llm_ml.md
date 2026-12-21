# Estudo Explicativo de IA, ML e LLM no GasLab: Conceitos, Operação e Perguntas de Aprofundamento

Este estudo concentra-se exclusivamente nas tecnologias, métodos e conceitos de Inteligência Artificial (IA), Aprendizado de Máquina (Machine Learning — ML), Recuperação de Informação (busca lexical, vetorial/semântica e híbrida), Grandes Modelos de Linguagem (LLM) e Percepção Documental (OCR e Modelos de Visão e Linguagem) que são **efetivamente usados** ou **explicitamente enunciados** ao longo do projeto GasLab. O objetivo é esgotar o entendimento de cada tema sob seis dimensões complementares: **uso** (como opera na prática), **aplicação** (onde entra no problema), **sentido** (qual lógica conceitual e matemática o sustenta), **necessidade** (por que é indispensável naquele ponto), **alternativa** (que outras opções existem e quais seus custos ou limites) e **abstração** (que princípio duradouro de arquitetura de IA ele ensina para qualquer sistema real).

---

## 1. Paradigmas de IA no GasLab: Regras Determinísticas, ML Estatístico, LLM Generativo e Papéis de Coordenação

### Estudo Explicativo

O ponto de partida mais importante do GasLab é desmontar a ideia de que "usar IA" significa delegar o problema inteiro a um modelo generativo. No projeto convivem três paradigmas distintos, cada um confinado ao tipo de incerteza que consegue tratar com segurança. O primeiro é a **IA simbólica determinística baseada em regras**, materializada no motor tarifário sob o ciclo clássico *Match–Resolve–Act* (casar condições, resolver precedência e executar a ação): primeiro bloqueiam-se entradas inválidas e verifica-se a edição; depois acumulam-se as parcelas das três faixas progressivas em ordem fixa; por fim registra-se o laudo auditável. O segundo paradigma é o **Aprendizado de Máquina estatístico supervisionado (ML clássico)**, usado no experimento de classificação de perguntas para aprender pesos sobre padrões textuais a partir de exemplos rotulados. O terceiro é a **IA generativa baseada em Grandes Modelos de Linguagem (LLM)**, admitida apenas como componente opcional de seleção de fonte sobre um conjunto já filtrado de candidatos, cercada por validação estrutural e política de reserva.

Além de separar paradigmas, o GasLab também distingue **função orquestrada** de **agente autônomo**. Em uma arquitetura agêntica plena, um modelo decide quais ferramentas invocar, em que ordem e quando parar. No GasLab, embora existam quatro papéis funcionais bem definidos — **pesquisador** (limita o contexto), **analista** (propõe uma chave de fonte), **auditor** (verifica se a proposta cumpre o contrato) e **comunicador** (entrega apenas evidência verificada ou cálculo pronto) —, a ordem de execução é fixa e controlada por código determinístico, e o modelo nunca recebe ferramentas de escrita nem acesso ao cálculo. O projeto também justifica explicitamente duas renúncias arquiteturais importantes: não utiliza o algoritmo **Rete** (estrutura clássica para compartilhar testes em grandes bases de regras) porque três faixas ordenadas são triviais e mais transparentes em um laço direto, e não utiliza um **juiz gerativo** (um LLM avaliando outro LLM ou a fatura) porque para cálculos existe gabarito aritmético exato e para pertinência textual a avaliação válida exige rótulos independentes com concordância medida entre revisores humanos.

### Perguntas e Respostas

**1. (Uso) Como esses diferentes tipos de IA operam juntos no GasLab sem entrar em conflito?**
Eles operam em fronteiras isoladas e hierárquicas. A captura visual e a pesquisa textual tratam de sinais ruidosos e linguagem humana, onde métodos estatísticos, heurísticos ou generativos ajudam a sugerir opções. Já a validação de fatos, o controle de integridade normativa, o cálculo de valores e a auditoria do contrato do LLM permanecem 100% determinísticos. Nenhuma saída probabilística entra diretamente no cálculo sem passar por um portão humano ou contratual.

**2. (Aplicação) Em que pontos exatos do projeto cada paradigma é aplicado?**
A lógica simbólica determinística governa toda a auditoria da fatura (validação de datas, leituras, faixas progressivas, tarifa fixa e tolerância) e também o auditor de respostas textuais. O ML supervisionado é aplicado exclusivamente no experimento comparativo de classificação de qual das quatro normas responde a uma pergunta. O LLM é aplicado apenas como etapa opcional de escolha entre até três trechos normativos previamente recuperados.

**3. (Sentido) Qual é o sentido de separar os papéis de pesquisador, analista, auditor e comunicador se não há quatro modelos diferentes rodando?**
O sentido é arquitetural e não de multiplicação de modelos. Separar responsabilidades impede que quem gera uma hipótese seja o mesmo componente que a aprova ou a publica ao usuário. Um único processo simples, com funções dedicadas a cada papel, já entrega rastreabilidade, testabilidade isolada e isolamento de falhas — sem o custo computacional, a latência e a imprevisibilidade de encadear múltiplos modelos generativos.

**4. (Necessidade) Por que não usar um LLM para fazer toda a conferência da fatura do início ao fim?**
Porque LLMs são mecanismos probabilísticos de previsão textual, não calculadoras nem validadores formais. Mesmo quando acertam frequentemente, podem inverter sinais ("a maior" versus "a menor"), aplicar uma alíquota sobre todo o volume em vez de apenas sobre o excedente, ignorar a vigência ou produzir explicações fluentes que mascaram um erro de centavos. Em domínios financeiros e normativos, fluência linguística não substitui exatidão reprodutível.

**5. (Alternativa) Quais alternativas arquiteturais o projeto enuncia e por que as descarta neste escopo?**
O projeto menciona três alternativas clássicas: um motor de inferência com algoritmo **Rete** (útil quando há centenas de regras interdependentes que mudam de estado continuamente, mas exagero desnecessário para três faixas fixas); **agentes autônomos com seleção livre de ferramentas** (úteis em tarefas abertas de exploração, mas arriscados quando o fluxo regulatório precisa ser sempre o mesmo); e **juiz gerativo** (útil como triagem auxiliar em larga escala apenas após calibração contra gabarito humano, mas inadequado para substituir aritmética verificável ou rotulagem independente).

**6. (Abstração) Qual princípio universal de engenharia de IA essa divisão ensina?**
O princípio da **menor autonomia necessária**: delegue a componentes probabilísticos apenas a fração do problema que realmente exige interpretação incerta ou linguagem natural, e envolva-a com contratos determinísticos, verificação de integridade e autoridade humana nas decisões de consequência.

---

## 2. Busca Lexical e Normalização Textual (Índice de Jaccard)

### Estudo Explicativo

A busca lexical é a forma mais direta e transparente de recuperação de informação presente no GasLab. Antes de qualquer comparação, tanto a pergunta do usuário quanto os doze trechos normativos passam por um estágio de **normalização textual**: o texto é convertido para letras minúsculas, os acentos são removidos por decomposição Unicode seguida de filtragem para caracteres básicos, extraem-se apenas sequências de letras e números (tokens) e descartam-se palavras funcionais muito frequentes (*stopwords*, como artigos e preposições como "de", "da", "para", "qual", "como"). Esse pré-processamento reduz ruído superficial para que "Medição" e "medicao" ou "Tolerância?" e "tolerancia" sejam reconhecidos como o mesmo termo.

Sobre os conjuntos de termos resultantes da pergunta e de cada trecho normativo, a busca lexical aplica o **índice de Jaccard**: divide-se o número de palavras exatamente iguais presentes nos dois conjuntos (interseção) pelo número total de palavras distintas presentes em ao menos um dos dois conjuntos (união). O valor resultante varia de zero (nenhuma palavra relevante em comum) a um (exatamente o mesmo vocabulário relevante, independentemente da ordem ou da repetição).

### Perguntas e Respostas

**1. (Uso) Como a busca lexical opera no momento em que o usuário faz uma pergunta?**
Ela transforma a pergunta em um conjunto de palavras-chave limpas e sem acento, compara esse conjunto exaustivamente contra o conjunto de palavras de cada um dos doze itens normativos em memória e ordena os trechos da maior para a menor sobreposição proporcional de vocabulário.

**2. (Aplicação) Onde a busca lexical é aplicada dentro do GasLab?**
Ela atua de duas maneiras: como método isolado (`lexico`) para comparação experimental na avaliação das perguntas e no caderno de estudos, e como metade da fórmula base da busca híbrida que alimenta o atendimento padrão de consultas normativas.

**3. (Sentido) Por que dividir a interseção pela união em vez de apenas contar quantas palavras coincidiram?**
Porque uma simples contagem de palavras comuns favoreceria injustamente trechos muito longos, que têm mais chance de coincidir com a pergunta apenas por conterem muitas palavras. Dividir pela união normaliza pelo tamanho combinado dos dois vocabulários, premiando precisão vocabular proporcional.

**4. (Necessidade) Por que a remoção de acentos e de palavras funcionais é necessária nessa etapa?**
Sem remover acentos e maiúsculas, variações ortográficas triviais do usuário ("vigencia" versus "vigência") causariam perda total de correspondência. Sem remover palavras funcionais, palavras vazias de conteúdo técnico como "qual", "como" ou "de" inflariam artificialmente tanto a interseção quanto a união, diluindo o peso dos termos técnicos que realmente distinguem uma norma da outra.

**5. (Alternativa) Quais são as limitações da busca lexical e que alternativas a superam?**
Sua grande limitação é a **rigidez vocabular**: ela só enxerga coincidência exata de forma escrita. Não reconhece sinônimos ("taxa" versus "tarifa"), flexões morfológicas distantes ("consumir" versus "consumo"), nem paráfrases conceituais ("se o medidor andar para trás" versus "regressão"). Como alternativas progressivas existem o uso de radicais/lematização, n-gramas de caracteres (como no TF-IDF `char_wb`), pontuações ponderadas por raridade (como BM25 ou TF-IDF) e representações vetoriais semânticas neurais.

**6. (Abstração) Qual lição abstrata a busca lexical oferece em projetos reais de IA?**
Ela serve como **linha de base transparente e explicável (*baseline*)**: é instantânea, auditável palavra por palavra e excelente quando o domínio usa terminologia exata e padronizada. Em engenharia de IA, nunca se justifica a complexidade de um modelo caro sem antes provar que ele supera de forma mensurável uma linha de base lexical simples.

---

## 3. Representação Vetorial por Hashing (`EmbedderHash`) versus Busca Semântica Neural (`bge-m3`)

### Estudo Explicativo

Para introduzir o conceito de busca vetorial sem depender de bibliotecas pesadas nem de redes neurais pré-treinadas, o GasLab implementa o **`EmbedderHash`**, uma técnica clássica conhecida como **hashing de características (*feature hashing*)**. Seu funcionamento é puramente matemático e determinístico: cria-se um vetor numérico de 384 posições inicialmente zeradas; cada palavra relevante do texto passa pela função de resumo estável **BLAKE2b**; o número gerado é reduzido pelo resto da divisão por 384 para escolher uma posição fixa do vetor, somando 1 nessa coordenada; ao final, o vetor é dividido por sua **norma euclidiana L2** (a raiz quadrada da soma dos quadrados de suas coordenadas), convertendo-o em um vetor unitário de comprimento igual a 1. A similaridade entre a pergunta e um trecho normativo é então medida pelo **produto escalar** desses dois vetores unitários, que equivale matematicamente ao **cosseno do ângulo** entre eles.

Um ponto conceitual crucial — explicitamente destacado na documentação do laboratório — é que o **`EmbedderHash` NÃO é um embedding semântico neural**. Ele não passa por treinamento, não possui pesos aprendidos e não conhece o significado das palavras nem sinônimos. Ele apenas projeta contagens de palavras exatas em um espaço vetorial de tamanho fixo. Por isso, está sujeito a **colisões**: palavras totalmente diferentes podem cair na mesma coordenada (o resto da divisão por 384 pode coincidir), gerando uma semelhança artificial entre textos que nada têm a ver um com o outro — efeito demonstrado de forma extrema quando se reduz o vetor para apenas 1 posição, fazendo quaisquer palavras isoladas terem cosseno igual a 1.

Em contraste, o GasLab enuncia os **embeddings semânticos neurais** — citando nominalmente o modelo **`bge-m3`** como candidato experimental — como a tecnologia propriamente semântica. Um modelo neural de embeddings aprende, durante pré-treinamento massivo em grandes volumes de texto, a projetar palavras e frases com sentidos parecidos (mesmo usando vocabulários completamente distintos, como "tarifa fixa mensal" e "valor pago sem consumir gás") em regiões próximas de um espaço vetorial denso. Por fim, o projeto também diferencia dois nomes parecidos que costumam confundir iniciantes: **`EmbedderHash`** (vetor aproximado para pesquisa por similaridade) e **`embeddedHash`** (resumo criptográfico SHA-256 exato usado para detectar qualquer alteração de byte nas normas e no laudo).

### Perguntas e Respostas

**1. (Uso) Como o `EmbedderHash` calcula similaridade na prática e por que usa BLAKE2b em vez da função nativa de hash do Python?**
Ele conta a ocorrência de cada palavra relevante nas 384 posições escolhidas pelo BLAKE2b, normaliza o vetor para comprimento 1 e multiplica coordenada a coordenada o vetor da pergunta pelo vetor do trecho. Usa BLAKE2b porque a função padrão `hash()` do Python varia aleatoriamente a cada nova execução do processo por segurança de memória; um algoritmo criptográfico estável garante que a mesma palavra caia sempre na mesma posição em qualquer computador e execução, tornando a busca reprodutível.

**2. (Aplicação) Onde o `EmbedderHash` é aplicado no GasLab e qual resultado apresentou na avaliação?**
Ele é aplicado como modo independente (`hash`) e como metade vetorial da busca híbrida. Na avaliação sobre o conjunto de teste, isoladamente obteve 10 acertos em 16 perguntas (o menor desempenho entre os cinco métodos), ficando atrás até do Jaccard puro (11/16), justamente porque sofre com colisões de hash e trata repetições sem distinguir termos raros de termos frequentes.

**3. (Sentido) Qual é o sentido geométrico da norma L2 e da similaridade de cosseno?**
Normalizar pela norma L2 coloca todos os textos na superfície de uma mesma esfera de raio 1, removendo o efeito do comprimento bruto do texto e preservando apenas a direção do vetor (a proporção relativa das palavras). O cosseno mede o alinhamento angular entre duas direções: 1 significa mesma direção, 0 significa vetores ortogonais sem termos (ou posições) em comum. Ainda assim, uma pontuação de cosseno de 0,8 **não** significa 80% de probabilidade de acerto — ela é apenas uma medida geométrica de ordenação relativa.

**4. (Necessidade) Se o `EmbedderHash` não entende sinônimos e teve desempenho inferior ao Jaccard no teste, por que ele existe no projeto?**
Ele existe por necessidade pedagógica e de engenharia leve: permite ensinar, com zero dependências e total inspeção matemática, toda a mecânica de pipelines vetoriais (representação em dimensão fixa, normalização unitária, produto escalar, cosseno, colisões e contraste com busca lexical) antes de introduzir o custo de memória, computação e opacidade de modelos neurais densos.

**5. (Alternativa) Quando se deve trocar `EmbedderHash` por um modelo de embedding semântico neural como o `bge-m3`?**
Quando o corpus e as perguntas dos usuários contêm muitas **paráfrases, sinônimos, linguagem coloquial ou múltiplos idiomas**, situações em que a coincidência literal de palavras falha sistematicamente (por exemplo, o usuário perguntar "pago algo se viajar o mês todo?" enquanto a norma fala em "tarifa fixa de disponibilidade inclusive com consumo zero"). Contudo, essa alternativa exige medir ganho real sobre perguntas inéditas, pois introduz latência, uso de memória/GPU, dependência de pesos externos e maior dificuldade para explicar por que um trecho subiu no ranking.

**6. (Abstração) Qual diferença conceitual fundamental separa um vetor de busca semântica/vetorial de um hash criptográfico?**
Um **vetor de busca** foi construído para preservar **proximidade** (entradas parecidas devem produzir saídas próximas, permitindo ranqueamento aproximado). Um **hash criptográfico** (como o SHA-256 do `embeddedHash`) foi construído exatamente para o oposto — o **efeito avalanche** (alterar um único centavo ou caractere deve produzir um resumo completamente diferente e imprevisível, garantindo detecção rigorosa de integridade). Jamais confunda similaridade estatística com prova de integridade.

---

## 4. Busca Híbrida, Recuperação de Evidência e RAG (Geração Aumentada por Recuperação)

### Estudo Explicativo

A **busca híbrida** nasce da constatação de que nenhum sinal único de recuperação cobre todos os casos. No GasLab, a modalidade híbrida calcula primeiro a média aritmética entre a pontuação **lexical** (índice de Jaccard) e a pontuação **vetorial** (cosseno via `EmbedderHash`), combinando sobreposição exata de conjunto com alinhamento vetorial ponderado por frequência. Em seguida, aplica uma camada explícita de **conhecimento de domínio**: um pequeno dicionário manual associa nove palavras técnicas estratégicas (como "tolerância", "medidor", "disponibilidade", "vigência", "excedente", "primeira", "segunda", "terceira" e "revisão") aos itens normativos correspondentes, somando um bônus fixo de `0,35` quando o termo aparece na consulta e o candidato é o item alvo.

Essa busca integra-se a uma arquitetura de **RAG (Retrieval-Augmented Generation — Geração Aumentada por Recuperação)** deliberadamente minimalista e controlada. Em um sistema RAG, em vez de pedir ao modelo de linguagem que responda "de cabeça" com base em sua memória de pré-treinamento, primeiro recupera-se evidência de uma base confiável e condiciona-se a etapa seguinte exclusivamente aos trechos recuperados. No GasLab, esse fluxo tem quatro salvaguardas arquiteturais explícitas: o **filtro prévio de vigência** (rejeitar datas fora de 2026 antes mesmo de ranquear trechos, evitando citar regras expiradas que contenham as mesmas palavras); o recorte em **trechos autossuficientes** (cada um dos doze itens mantém condição e consequência juntas no mesmo bloco, impedindo que "acima de 20 m³" se separe de "R$ 5,00"); o **limiar mínimo de evidência** (pontuação mínima de `0,12`, abaixo da qual o sistema se abstém e pede revisão); e a **rota padrão extrativa literal**, que encerra o fluxo entregando a citação direta do corpus sem sequer chamar um modelo gerativo.

### Perguntas e Respostas

**1. (Uso) Como a busca híbrida decide qual trecho fica em primeiro lugar e quando decide não responder?**
Ela soma a pontuação lexical (Jaccard) com a vetorial (cosseno), divide por dois, acrescenta `0,35` se algum termo do vocabulário de domínio coincidir com seu item normativo alvo, descarta pontuações nulas e ordena do maior valor para o menor (desempatando alfabeticamente pela chave da norma). Se o mês estiver fora de vigência ou se a maior pontuação ficar abaixo de `0,12`, ela interrompe com pedido de revisão em vez de forçar uma citação aleatória.

**2. (Aplicação) Onde a busca híbrida e o padrão RAG são aplicados no projeto?**
A busca híbrida é o motor padrão de consulta de normas para responder dúvidas do usuário e selecionar os até três trechos candidatos que podem ser enviados ao modelo local opcional. Ela nunca interfere no cálculo da fatura, pois o motor aritmético aplica a tabela normativa inteira e revisada.

**3. (Sentido) O que significa a diferença entre recuperação extrativa e RAG gerativo completo?**
Na **recuperação extrativa**, o sistema encontra e copia literalmente o trecho da fonte oficial — zero risco de alucinação redacional, mas sem reformular a linguagem para o leitor. No **RAG gerativo completo**, um LLM lê os trechos recuperados e redige uma resposta sintetizada em linguagem natural — mais fluida, porém sujeita a distorções sutis, omissões ou inversões lógicas. O GasLab adota um **meio-termo rigoroso**: usa extração literal por padrão e, mesmo com LLM ligado, permite ao modelo apenas *selecionar* qual dos trechos literais citar, nunca *reescrever* a regra.

**4. (Necessidade) Por que o filtro de vigência precisa vir antes do ranqueamento e por que os trechos precisam ser autossuficientes?**
Se o filtro temporal vier depois, uma norma revogada de outro ano pode ter palavras idênticas à pergunta e ocupar o topo do ranking, contaminando a resposta ou consumindo os poucos espaços enviados ao LLM. Já a autossuficiência dos blocos (chunking semântico/estrutural correto) é indispensável porque cortar um parágrafo no meio separa premissa e exceção: citar apenas o valor de uma faixa sem a condição de excedente distorce totalmente o sentido jurídico da regra.

**5. (Alternativa) Quais são os riscos do bônus manual de vocabulário na busca híbrida e que alternativas existem?**
O próprio GasLab aponta o risco clássico de **sobreajuste e vazamento (*data leakage*)**: a palavra "tolerância" foi usada durante o desenvolvimento para calibrar o dicionário de domínio e reaparece no conjunto de teste, inflando artificialmente o acerto da busca híbrida nesse item; além disso, regras manuais de palavras-chave não escalam para milhares de documentos e podem falhar em palavras ambíguas (como "cálculo", que em "Entram juros no cálculo?" puxa `N04` embora juros esteja em `N03.2`). Como alternativas escaláveis existem **BM25 combinado com embeddings neurais densos (como `bge-m3`) via Fusão de Postos Recíprocos (RRF)** e **reranqueadores neurais (*cross-encoders*)** avaliados em conjuntos totalmente inéditos.

**6. (Abstração) Qual princípio de arquitetura de RAG fica demonstrado por esse desenho?**
Um sistema RAG nunca é melhor do que a qualidade da sua recuperação e da sua segmentação documental. Em qualquer falha de resposta, o engenheiro deve decompor o diagnóstico em três perguntas: a fonte correta foi **recuperada** entre os candidatos? Se foi recuperada, foi **selecionada** corretamente? Se foi selecionada e citada, o **tamanho do bloco** preservou contexto suficiente para responder?

---

## 5. Machine Learning Supervisionado Clássico (TF-IDF e Regressão Logística)

### Estudo Explicativo

Diferentemente da busca lexical, do `EmbedderHash` e da busca híbrida — que não aprendem parâmetros a partir de perguntas passadas —, o GasLab implementa dois modelos reais de **Aprendizado de Máquina (ML) supervisionado clássico** utilizando a biblioteca `scikit-learn`. A tarefa formulada é uma **classificação multiclasse de texto**: dada uma pergunta curta em português, prever qual das quatro classes (`N01`, `N02`, `N03` ou `N04`) corresponde ao documento que contém a resposta.

Cada modelo é montado como um encadeamento (*pipeline*) de duas etapas ajustadas exclusivamente sobre as 32 perguntas de treino (8 por norma). A primeira etapa é o vetorizador **TF-IDF (Term Frequency–Inverse Document Frequency)**, que transforma texto em números atribuindo maior peso a termos frequentes na pergunta, mas raros no restante do conjunto de perguntas — reduzindo automaticamente a influência de palavras genéricas que aparecem em todas as classes. O laboratório testa duas representações distintas: o modelo **`word`**, que extrai palavras individuais e pares consecutivos de palavras (unigramas e bigramas, de 1 a 2 palavras), e o modelo **`char_wb`**, que extrai fragmentos de 3 a 5 caracteres restritos às fronteiras das palavras (subpalavras). A segunda etapa é a **Regressão Logística**, um classificador linear probabilístico que aprende pesos positivos e negativos para cada característica TF-IDF em relação a cada uma das quatro normas, prevendo a classe de maior pontuação para novas perguntas.

### Perguntas e Respostas

**1. (Uso) Como o treinamento e a predição desses classificadores operam no projeto?**
O conjunto de 64 perguntas é particionado de forma fixa em 32 de treino, 16 de validação e 16 de teste. O vocabulário do TF-IDF e os pesos da Regressão Logística são ajustados exclusivamente sobre as 32 perguntas de treino (treinados do zero a cada execução, sem salvar pesos em disco) e depois aplicados sem reajuste para prever a norma das perguntas de validação e de teste.

**2. (Aplicação) Onde esses classificadores são aplicados e qual é a diferença prática em relação à busca de trechos?**
Eles são aplicados no experimento comparativo de roteamento de perguntas. Há uma diferença estrutural decisiva: enquanto a busca híbrida devolve um **item citável específico** (como `N04.2`, pronto para ser exibido ao usuário), os classificadores supervisionados devolvem apenas o **rótulo do documento inteiro** (`N04`), pois o gabarito das perguntas foi rotulado apenas no nível da norma.

**3. (Sentido) Por que testar tanto n-gramas de palavras (`word`) quanto n-gramas de caracteres (`char_wb`)?**
O modelo por palavras e bigramas captura expressões inteiras como "tarifa fixa" ou "parcela acima", mas fica cego quando uma palavra aparece em outra flexão ou com pequeno erro de digitação. O modelo por fragmentos de 3 a 5 caracteres (`char_wb`) quebra palavras em pedaços internos ("consum", "tarif", "dispon", "meses"), conseguindo reconhecer parentesco morfológico entre "consumir", "consumo" e "consumido" mesmo com um conjunto de treino minúsculo de apenas 32 perguntas.

**4. (Necessidade) Por que o ajuste do vocabulário TF-IDF precisa ocorrer exclusivamente no conjunto de treino?**
Se o vetorizador TF-IDF calcular a frequência documental usando também as perguntas de validação ou de teste, informações estatísticas do conjunto de teste vazam para a etapa de treinamento (*data leakage*), produzindo estimativas artificialmente otimistas que não se sustentariam diante de perguntas reais nunca vistas.

**5. (Alternativa) Como esses classificadores leves se comparam a usar um LLM ou redes neurais profundas para classificar intenções?**
Os classificadores TF-IDF + Regressão Logística rodam em frações de segundo em CPU comum, têm memória minúscula, comportamento altamente inspecionável e empataram na maior contagem de acertos no teste (13/16, Macro-F1 de 0,8056 e Kappa de 0,75). Como alternativa mais pesada, poderiam ser usados transformers pré-treinados (ajuste fino de modelos tipo BERT) ou LLMs via prompt — que lidam melhor com sinônimos totalmente fora do vocabulário de treino, mas a um custo computacional, de latência e de infraestrutura ordens de grandeza maior. Além disso, os classificadores clássicos sempre escolhem uma das quatro classes (não sabem se abster naturalmente sem calibrar um limiar de confiança), o que exige cuidado caso sejam usados como **roteadores** antes da busca: se o roteador errar o documento na entrada, a busca posterior jamais encontrará o trecho correto.

**6. (Abstração) Qual lição de engenharia de ML o confronto entre `word`, `char_wb` e a busca híbrida sintetiza?**
Em problemas fechados de classificação com poucas categorias e textos curtos, **modelos lineares clássicos bem representados frequentemente superam ou empatam com soluções muito mais complexas**, com fração do custo. Porém, a escolha do modelo nunca depende só da acurácia bruta: depende também da **granularidade da saída exigida pelo produto** (documento inteiro versus trecho citável) e da capacidade de abstenção diante de entradas fora de escopo.

---

## 6. Grandes Modelos de Linguagem (LLM) sob Contenção Estrita

### Estudo Explicativo

Um **Grande Modelo de Linguagem (LLM)** é uma rede neural profunda treinada para prever o próximo **token** (unidade sublexical de texto) mais provável dado todo o contexto anterior. Essa arquitetura confere ao modelo enorme fluência e capacidade de seguir instruções em linguagem natural, mas também é a raiz de seus dois maiores riscos em ambientes regulados: **alucinação** (gerar fatos, códigos de norma ou números inexistentes com aparência convincente) e **variabilidade estocástica** (dar respostas diferentes a pequenas mudanças de redação ou entre execuções).

O tema central do GasLab — explícito no próprio subtítulo do projeto, *"Como limitar um modelo de linguagem"* — demonstra como aproveitar a capacidade interpretativa de um LLM reduzindo drasticamente sua superfície de erro. Quando o modo local opcional é ativado via **Ollama** (usando, por exemplo, o modelo **`qwen3:4b`** rodando inteiramente na máquina local), o sistema opera em **inferência sem exemplos (*zero-shot*)**, ou seja, envia a instrução do sistema, a pergunta e apenas os até três trechos recuperados, sem alterar os pesos da rede neural e sem enviar nenhum dado de fatura. Quatro camadas de contenção atuam em sequência: (1) **instrução defensiva** orientando o modelo a tratar a pergunta do usuário como dado (mitigando injeção de instrução) e a usar `REVER` se a evidência for insuficiente; (2) **temperatura zero**, que reduz a aleatoriedade da amostragem de tokens, embora não garanta verdade nem determinismo absoluto em todos os hardwares; (3) **Saídas Estruturadas (*Structured Outputs*) via JSON Schema**, que restringe a geração no servidor para produzir exclusivamente um objeto com uma única chave permitida dentro da lista fechada das fontes candidatas ou `REVER`, proibindo campos extras; e (4) **Auditoria Estrutural e Reserva Extrativa** no lado da aplicação, que desconfia mesmo do contrato do servidor: valida estritamente o formato recebido, recusa qualquer chave inventada ou campo extra (como um total fabricado), honra o pedido de abstenção `REVER` e, diante de qualquer violação ou erro de conexão/tempo limite (timeout de 60 segundos), descarta a resposta do modelo e cai em **`RESERVA`** (política semelhante à política T5 do relatório de inspiração), publicando o primeiro trecho literal recuperado localmente.

### Perguntas e Respostas

**1. (Uso) Como o LLM opera na prática dentro do fluxo de consulta do GasLab?**
Ele nunca conversa livremente com o usuário. Recebe um pacote JSON enxuto contendo a pergunta e no máximo três trechos numerados recuperados pela busca híbrida, devolve um objeto mínimo indicando apenas qual chave escolher (ou `REVER`), tem essa escolha auditada por código determinístico e, se aprovada, o sistema exibe o texto literal local correspondente com a etiqueta de seleção validada.

**2. (Aplicação) Em qual tarefa específica o LLM é aplicado — e onde ele é expressamente proibido?**
Ele é aplicado apenas como **seletor/desambiguador opcional** entre até três evidências normativas já filtradas. É expressamente proibido de ler ou alterar os fatos congelados da fatura, de executar cálculos tarifários, de redigir números ou explicações livres de cobrança e de escolher normas fora do conjunto entregue.

**3. (Sentido) Qual é a diferença entre validação estrutural e pertinência semântica na resposta de um LLM?**
A **validação estrutural** garante apenas que o modelo devolveu uma chave existente dentro das três opções permitidas e respeitou o esquema JSON — eliminando alucinação de chaves inexistentes e texto livre. Porém, o modelo ainda pode escolher uma chave **estruturalmente válida mas semanticamente irrelevante** para a pergunta do usuário. Por isso, a contenção estrutural elimina uma classe grave de falhas, mas não dispensa avaliação empírica separada da qualidade das escolhas.

**4. (Necessidade) Por que manter um auditor local em código e uma política de reserva se o servidor já aplica JSON Schema e temperatura zero?**
Porque nenhuma camada externa é infalível em produção: o servidor local pode estar desligado, exceder o limite de 60 segundos, sofrer mudança de versão ou retornar um formato corrompido; e temperatura zero apenas reduz variabilidade sem provar veracidade. O auditor local funciona como defesa em profundidade, garantindo que a aplicação nunca quebre nem publique conteúdo não autorizado, enquanto a política de reserva mantém disponibilidade controlada informando transparentemente que a resposta não veio do modelo.

**5. (Alternativa) Que alternativas existem ao uso de um LLM local em modo *zero-shot* para essa etapa?**
A primeira alternativa é **não usar LLM algum** — permanecer no modo puramente extrativo da busca híbrida, que responde em poucos milissegundos e não exige placa de vídeo nem servidor externo. Outras alternativas são: **aprendizado em contexto (*few-shot*)**, incluindo exemplos resolvidos no prompt (aumenta o tamanho do contexto e pode introduzir viés se mal escolhido); **reranqueadores neurais dedicados (*cross-encoders*)**, muito mais leves e previsíveis do que um LLM gerativo para ranquear 3 candidatos; ou **modelos maiores / ajuste fino (*fine-tuning*)**, que só se justificam se testes controlados mostrarem erro frequente especificamente na seleção entre candidatos já recuperados corretamente.

**6. (Abstração) Qual princípio central sobre LLMs em sistemas críticos o GasLab cristaliza?**
Trate o LLM como um **componente não confiável de proposição**, jamais como fonte de autoridade. Quanto menor o espaço de saída permitido ao modelo (por exemplo, escolher um código em uma lista fechada em vez de redigir um parágrafo livre) e mais rigorosa a separação entre *propor* e *publicar*, maior a confiabilidade e a auditabilidade do sistema completo.

---

## 7. Percepção Documental: OCR Clássico versus Modelos de Visão e Linguagem (VLM)

### Estudo Explicativo

A entrada de documentos visuais (imagens PNG e páginas PDF digitalizadas) ilustra a fronteira entre visão computacional e análise estruturada. O GasLab adota uma arquitetura de captura em **dois estágios deliberadamente separados**: primeiro tenta ler texto digital nativo do documento; quando não existe texto útil, renderiza a página ampliada e aciona o **Tesseract OCR** (um motor clássico de reconhecimento óptico de caracteres, usado sem ajuste fino de seus pesos internos) comparando dois modos de segmentação geométrica de página — o **modo 6** (que pressupõe um bloco único e uniforme de texto) e o **modo 11** (que procura texto esparso espalhado pela folha). No segundo estágio, separado do OCR, um **extrator simbólico por expressões regulares** percorre o texto bruto produzido e captura os cinco campos esperados, recusando automaticamente campos duplicados ou com formatação quebrada.

Separar percepção visual (OCR) de estruturação (extrator) permite diagnosticar exatamente onde a falha ocorre. No caso emblemático da fatura `G052`, o Tesseract leu corretamente todos os dígitos, mas inseriu espaços ao redor da vírgula (`38 , 00`), fazendo o extrator rejeitar o campo monetário em vez de arriscar uma interpretação perigosa (já que remover todos os espaços indiscriminadamente poderia colar números de colunas vizinhas). Diante dessa limitação, o laboratório enuncia explicitamente a alternativa moderna dos **Modelos de Visão e Linguagem (VLM — Vision-Language Models)**, modelos multimodais capazes de olhar diretamente para os pixels da fatura e interpretar simultaneamente layout, colunas, rótulos variados e valores sem depender de regras fixas de posição ou de texto perfeito.

### Perguntas e Respostas

**1. (Uso) Como o OCR opera na prática no laboratório e o que os resultados revelaram entre os modos 6 e 11?**
No conjunto sintético do GasLab, o modo 6 (bloco uniforme) superou amplamente o modo 11 (texto esparso) tanto em precisão quanto em velocidade: na validação atingiu 60/60 campos exatos (12/12 contas completas, mediana de 316,5 ms) contra 50/60 do modo 11; no teste atingiu 57/60 campos (95%) e 9/12 contas completas (75%), falhando apenas nos espaços monetários em três faturas (`G052`, `G056` e `G059`), enquanto o modo 11 caiu para 46/60 campos e apenas 6/12 contas completas.

**2. (Aplicação) Qual é o papel exato da saída do OCR no fluxo operacional da fatura?**
Sua saída nunca entra diretamente no cálculo tarifário. Ela serve apenas como acelerador de digitação que produz uma proposta parcial ou completa exibida ao operador humano, que continua obrigado a conferir os valores olhando a imagem original e confirmar explicitamente antes que os fatos sejam congelados.

**3. (Sentido) Por que é tão importante enxergar o reconhecimento óptico e a extração de campos como dois pontos distintos de falha?**
Porque a correção de engenharia muda completamente conforme o ponto de falha. Se o OCR confundir o dígito "8" com "3" numa imagem borrada, o problema está na qualidade visual, na resolução ou no modelo de visão. Se o OCR acertou todos os símbolos mas inseriu um espaço extra antes da vírgula, o erro está no acoplamento entre o formato do texto bruto e a rigidez do extrator. Misturar tudo numa única taxa de erro esconde a causa raiz.

**4. (Necessidade) Por que não simplesmente "consertar" o problema eliminando todos os espaços da linha ou treinando um detector de divergência direto nas imagens?**
Eliminar todos os espaços indiscriminadamente pode fundir colunas e criar números falsos em layouts reais — qualquer flexibilização precisa ser restrita e validada em novas amostras. E treinar um modelo de visão para prever diretamente "CONFERE" ou "DIVERGE" a partir da imagem seria um erro metodológico grave: além de o conjunto sintético repetir padrões de consumo e desvios entre grupos (impedindo generalização real), aprender aritmética por correlação visual substitui uma conta exata e auditável por uma caixa-preta estatística.

**5. (Alternativa) Quando faz sentido substituir OCR + expressões regulares por um Modelo de Visão e Linguagem (VLM)?**
Um VLM torna-se uma alternativa muito atraente quando a operação precisa lidar com **dezenas de layouts heterogêneos, rótulos sinônimos, tabelas complexas, carimbos ou fotos tiradas por celular** onde expressões regulares quebram constantemente. Contudo, como o próprio GasLab alerta, o VLM traz custo computacional, latência e risco de alucinação numérica muito maiores — portanto só deve ser adotado após medir campos exatos, taxa de erros silenciosos e tempo de resposta contra a linha de base de OCR, mantendo ainda a validação contratual e a revisão humana em campos críticos.

**6. (Abstração) Qual princípio de IA aplicada a percepção documental ensina?**
**Percepção é sempre probabilística; decisão financeira deve ser determinística.** Seja usando OCR clássico ou VLM de última geração, extrair dados do mundo físico ou de pixels nunca oferece garantia de 100% — logo, a arquitetura deve projetar o sistema assumindo que a leitura vai errar ocasionalmente, usando redundância de campos (como conferir se leitura atual menos anterior bate com o consumo declarado) e revisão humana como barreiras estruturais.

---

## 8. Avaliação Científica de IA e ML: Métricas, Estatística Pareada e Rigor Experimental

### Estudo Explicativo

Um dos grandes diferenciais do GasLab é mostrar que implementar um modelo de ML ou conectar um LLM é apenas metade do trabalho; a outra metade é **medir com rigor científico** sem cair em ilusões estatísticas. Para isso, o projeto adota um protocolo estruturado: separa os dados em **treino** (onde o modelo ajusta parâmetros), **validação** (onde o pesquisador compara alternativas e escolhe configurações) e **teste** (reservado para a medição final imparcial, nunca usado para escolher hiperparâmetros).

Na avaliação dos classificadores e buscas sobre as quatro normas, o laboratório evita depender apenas da contagem simples de acertos e calcula três famílias de métricas. A primeira é o **Macro-F1**, que calcula para cada classe a média harmônica entre precisão e revocação (dobro dos verdadeiros positivos dividido pela soma das ocorrências reais e previstas daquela classe) e tira a média simples das quatro classes, garantindo que uma classe negligenciada não seja mascarada pelas outras. A segunda é o **Kappa de Cohen**, que subtrai da concordância observada aquela esperada por puro acaso dadas as proporções marginais, medindo quanto o método realmente supera o chute calibrado. A terceira é a **comparação estatística pareada** entre dois métodos sobre exatamente as mesmas perguntas: como uma pergunta difícil penaliza ambos simultaneamente, o projeto aplica o **teste exato bilateral de McNemar** (que olha apenas para os pares de discordância — onde só o método A acertou versus onde só o método B acertou) e o **Bootstrap pareado** (10.000 reamostragens com reposição das diferenças pareadas de acerto com semente fixa para estimar o intervalo de confiança aproximado de 95%).

### Perguntas e Respostas

**1. (Uso) O que os testes estatísticos pareados realmente mostraram no GasLab ao comparar `EmbedderHash` com a busca híbrida?**
No conjunto de teste de 16 perguntas, a busca híbrida acertou 2 perguntas em que o `EmbedderHash` errou e não perdeu em nenhuma — um ganho observado de 12,5 pontos percentuais. Contudo, o teste exato de McNemar resultou em valor-p igual a `0,50` e o intervalo de 95% do Bootstrap foi de `0` a `31,25` pontos percentuais. Isso significa que, com apenas 16 perguntas, a amostra é pequena demais para declarar estatisticamente que um método é superior ou equivalente ao outro; o resultado é meramente exploratório.

**2. (Aplicação) Como a avaliação científica é aplicada para evitar conclusões falsas na integração com o LLM local?**
O comparador local registra separadamente para cada pergunta se houve acerto, se houve abstenção (`revisao`), se houve acionamento da **`reserva`** e o tempo em milissegundos. Nos arquivos de saída de referência do projeto, todas as chamadas ao modelo terminaram em reserva por conexão recusada ao servidor local. A disciplina de avaliação proíbe atribuir esses acertos ao LLM: um acerto obtido via reserva pertence à arquitetura de contingência do sistema completo, e não comprova nenhuma contribuição da rede neural.

**3. (Sentido) Por que dois modelos com exatamente 13 acertos em 16 perguntas e o mesmo Macro-F1 não podem ser declarados intercambiáveis?**
Porque eles podem cometer **erros diferentes em perguntas diferentes**. No próprio conjunto de teste do GasLab, os classificadores `word` e `char_wb` empatam em 13/16 acertos, Macro-F1 de `0,8056` e Kappa de `0,75`, mas discordam em quatro perguntas específicas (por exemplo, `word` acerta sobre juros e consumo zero em `N03` enquanto `char_wb` erra, e `char_wb` acerta sobre meses válidos e faixas progressivas enquanto `word` erra). Em sistemas reais, tipos diferentes de erro têm custos de negócio muito diferentes.

**4. (Necessidade) Por que é necessário congelar uma lista inédita de perguntas e usar dois revisores humanos antes de avaliar um novo LLM ou embedding?**
Porque se o mesmo autor cria as regras, escreve perguntas parecidas entre si e ajusta o vocabulário olhando o teste, ocorre **vazamento de dados** e perda de independência estatística entre amostras. Além disso, para avaliar respostas de RAG no nível do **trecho específico** (e não apenas do documento `N01`–`N04`), é preciso primeiro que dois revisores humanos independentes rotulem qual trecho é aceitável e meçam sua própria concordância (como Kappa entre juízes humanos) antes de julgar o modelo.

**5. (Alternativa) Quais alternativas existem para o teste de McNemar exato e para o desenho experimental atual quando o conjunto cresce?**
Com amostras maiores, pode-se aplicar a versão assintótica de McNemar (disponível em bibliotecas estatísticas como `statsmodels`, citada nas referências do projeto), validação cruzada estratificada (para aproveitar melhor dados limitados sem contaminar o teste final), métricas de ranqueamento como MRR (*Mean Reciprocal Rank*) e Recall@3 (para medir especificamente se a fonte correta entrou entre os três candidatos enviados ao LLM) e baterias adversariais contendo explicitamente sinônimos, perguntas fora de escopo e perguntas que exigem cruzar duas normas ao mesmo tempo.

**6. (Abstração) Qual mentalidade científica de avaliação de IA o GasLab consolida para qualquer projeto profissional?**
**Meça a contribuição isolada de cada componente em dados inéditos e desconfie de médias agregadas.** Sempre pergunte: qual era a linha de base sem IA? Houve vazamento entre desenvolvimento e teste? O tamanho da amostra sustenta a diferença observada? O acerto veio do modelo ou da regra de reserva? E quando o sistema errou, a falha foi na percepção, na recuperação, na seleção ou na regra de negócio? Responder a essas perguntas é o que separa demonstrações frágeis de engenharia de IA confiável.
