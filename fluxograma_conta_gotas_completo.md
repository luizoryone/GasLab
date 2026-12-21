# Projeto Conta-Gotas do GasLab: Fluxograma Mínimo Real e Cálculos Integrais de Ponta a Ponta

Imagine o GasLab completo como um **reservatório inteiro** (60 faturas visuais, 64 perguntas, 4 normas PDF, 12 trechos indexados, 5 métodos de recuperação/classificação e 10.000 reamostragens estatísticas). Este documento aplica a metodologia do **conta-gotas**: extrai a **menor amostra real possível** que percorre **100% das etapas, cálculos, interações e fórmulas do projeto**, sem pular ou omitir nenhuma operação intermediária.

Nossa microamostra real do reservatório usa exatamente:
- **Duas faturas sintéticas reais do conjunto de teste:** `G052.png` (caso `CONFERE`, com falha real de OCR) e `G057.png` (caso `DIVERGE`, com consumo `25 m³` cobrado a `R$ 106,00` contra `R$ 103,00` esperados).
- **Duas perguntas reais do conjunto de teste:** `"Qual a tolerância em centavos?"` (alvo `N04`, item `N04.2`) e `"Entram juros no cálculo?"` (alvo `N03`, item `N03.2` — caso adverso real que revela colisões de hash e comportamento de vetor nulo no ML).

---

## Fluxograma Mestre da Mínima Parte Funcional Real (End-to-End)

```mermaid
flowchart TD
    E1["Etapa 1: Geracao Sintetica (G052 e G057 + 2 Perguntas de Teste)"] --> E2["Etapa 2: Publicacao e Integridade SHA-256 (normas/ + edicao.json)"]
    E2 --> E3["Etapa 3: Captura Visual OCR Modos 6 vs 11 + Regex (leitura.py)"]
    E3 --> E4["Etapa 4: Portao Humano, Congelamento Fatos e Validacao (motor.py)"]
    E4 --> E5["Etapa 5: Motor Simbolico em Centavos + Conferencia (saida/laudo.json)"]

    E2 --> E6["Etapa 6: Busca Lexical Jaccard + Vetorial EmbedderHash + Hibrida (busca.py)"]
    E1 --> E6
    E6 --> E7["Etapa 7: Contencao LLM Local Zero-Shot + Auditor + Reserva (Ollama)"]
    E1 --> E8["Etapa 8: ML TF-IDF + Regressao Logistica + Estatistica Pareada (avaliar.py)"]
    E6 --> E8
```

---

## Etapa 1 — Geração Sintética das Faturas e Estruturação da Base de Perguntas

### Enunciado da Etapa
Antes que o sistema possa ler imagens, conferir contas ou avaliar algoritmos de IA, é necessário construir **dados sintéticos controlados com gabarito matemático independente**, garantindo privacidade absoluta (zero dados reais) e reprodutibilidade.

### O Que Será Feito, Como e Por Quê
Serão construídos dois registros visuais sintéticos (`G052.png` e `G057.png`) com a lógica exata de [gerar_base.py](file:///F:/CURSOEMCURSO/GasLab/gerar_base.py) e duas consultas da partição de teste de [perguntas.txt](file:///F:/CURSOEMCURSO/GasLab/perguntas.txt). A construção usa uma fórmula de cobrança por segmentos independente do motor oficial, para servir de **oráculo imparcial**, e aplica variações visuais controladas (layout e degradação) para estressar o OCR.

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

O gerador percorre o índice global $i \in \{0, \dots, 59\}$ definindo:
- Partição: `treino` se $i < 36$, `validacao` se $36 \le i < 48$, `teste` se $i \ge 48$.
- Índice cíclico de cenário: $j = i \bmod 12$.
- Tabela fixa de volumes: $Q = [0, 1, 9, 10, 11, 19, 20, 21, 25, 30, 44, 70]$.
- Tabela fixa de desvios em centavos: $\Delta = [0, 1, -2, 0, 100, -1, 2, 0, 300, -50, 0, 10]$.
- Leitura anterior determinística: $a = 138 + 17 \cdot i$.
- Leitura atual: $\text{atual} = a + q$.
- Mês de competência: $\text{2026-} (1 + \lfloor i / 5 \rfloor)$.
- Fórmula do **oráculo independente** (em centavos inteiros):
  $$\text{bruto}(q) = 800 + \begin{cases} 300q & \text{se } q \le 10 \\ 3000 + 400(q - 10) & \text{se } 10 < q \le 20 \\ 7000 + 500(q - 20) & \text{se } q > 20 \end{cases}$$
- Valor cobrado gravado na imagem: $\text{cobrado} = \text{bruto} + \delta$, formatado com vírgula na imagem e ponto no rótulo.
- Estilo visual: $\text{estilo} = \lfloor i / 12 \rfloor$; efeito visual: `['limpa', 'inclinada', 'reduzida'][j % 3]`.

**Aplicação integral na Gota A (`G052.png`, $i = 51$):**
- $i = 51 \ge 48 \Rightarrow \text{grupo} = \text{teste}$; $j = 51 \bmod 12 = 3$; $\text{estilo} = \lfloor 51/12 \rfloor = 4$; $\text{efeito} = 3 \bmod 3 = 0 \Rightarrow \text{limpa}$ (imagem $1000 \times 1000$ px sem rotação nem borramento, com deslocamento horizontal de coluna em $x = 655$ por ser `estilo == 4`).
- $q = Q[3] = 10\text{ m}^3$; $\delta = \Delta[3] = 0$; $a = 138 + 17 \times 51 = 138 + 867 = 1005$; $\text{atual} = 1005 + 10 = 1015$; $\text{mes} = \text{2026-} (1 + \lfloor 51/5 \rfloor) = \text{2026-11}$.
- Oráculo independente: como $q = 10 \le 10$, $\text{bruto} = 800 + 300 \times 10 = 3800\text{ centavos}$ (`R$ 38,00`).
- Valor cobrado: $3800 + 0 = 3800 \Rightarrow \text{"38.00"}$; como $|0| \le 1 \Rightarrow \text{status} = \text{CONFERE}$.

**Aplicação integral na Gota B (`G057.png`, $i = 56$):**
- $i = 56 \ge 48 \Rightarrow \text{grupo} = \text{teste}$; $j = 56 \bmod 12 = 8$; $\text{estilo} = \lfloor 56/12 \rfloor = 4$; $\text{efeito} = 8 \bmod 3 = 2 \Rightarrow \text{reduzida}$ (redimensionada para $390 \times 390$ px e filtrada com desfoque gaussiano de raio $0{,}8$).
- $q = Q[8] = 25\text{ m}^3$; $\delta = \Delta[8] = +300$; $a = 138 + 17 \times 56 = 138 + 952 = 1090$; $\text{atual} = 1090 + 25 = 1115$; $\text{mes} = \text{2026-} (1 + \lfloor 56/5 \rfloor) = \text{2026-12}$.
- Oráculo independente: como $q = 25 > 20$, $\text{bruto} = 800 + 7000 + 500 \times (25 - 20) = 7800 + 2500 = 10300\text{ centavos}$ (`R$ 103,00`).
- Valor cobrado: $10300 + 300 = 10600 \Rightarrow \text{"106.00"}$; como $|300| > 1 \Rightarrow \text{status} = \text{DIVERGE}$.

**Construção das duas perguntas-gota em [perguntas.txt](file:///F:/CURSOEMCURSO/GasLab/perguntas.txt):**
- Cada linha $i \in \{1,2,3,4\}$ corresponde à norma `N0i` e traz 16 perguntas separadas por `|`, indexadas por $j \in \{0,\dots,15\}$: `treino` ($0 \le j < 8$), `validacao` ($8 \le j < 12$) e `teste` ($12 \le j < 16$).
- **Pergunta-Gota 1:** linha 4 (`N04`), posição $j = 12$ (`teste`) $\rightarrow$ `"Qual a tolerância em centavos?"`.
- **Pergunta-Gota 2:** linha 3 (`N03`), posição $j = 12$ (`teste`) $\rightarrow$ `"Entram juros no cálculo?"`.

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Dados Sintéticos (*Synthetic Data*):** imagens e textos fabricados artificialmente com `Pillow` (`Image`, `ImageDraw`, `ImageFont`, `ImageFilter`). *Aplicação:* criar casos de teste com degradação controlada (`limpa`, `inclinada`, `reduzida`). *Porquê:* elimina risco de privacidade e garante conhecimento exato da verdade-terreno (*ground truth*).
- **Oráculo Independente (*Test Oracle*):** cálculo alternativo por fórmula fechada em segmentos, distinto do laço de faixas do motor. *Aplicação:* gravar o gabarito em [base/rotulos.jsonl](file:///F:/CURSOEMCURSO/GasLab/base/rotulos.jsonl). *Porquê:* evita testar um programa contra ele mesmo.
- **Particionamento Fixo (Treino / Validação / Teste):** separação estanque das amostras. *Porquê:* impede contaminação entre desenvolvimento e avaliação final.

### Conclusão e Transição
Agora o sistema possui entradas sintéticas rastreáveis e seus gabaritos independentes gravados. Antes de processar qualquer fatura ou pergunta, porém, o sistema precisa selar e verificar a integridade das normas na Etapa 2.

---

## Etapa 2 — Publicação Canônica e Portão de Integridade Criptográfica das Normas

### Enunciado da Etapa
Nenhuma regra tarifária ou busca textual pode ser executada se houver dúvida de que os documentos normativos locais foram alterados após a revisão humana.

### O Que Será Feito, Como e Por Quê
Demonstra-se como uma norma (`N04`) é convertida em bytes canônicos, selada com **SHA-256** em [normas.py](file:///F:/CURSOEMCURSO/GasLab/normas.py) e [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json), e verificada em tempo real por `motor.verificar()` antes de liberar tanto o cálculo quanto a busca.

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

Tomando a norma `N04` (*Conferência e revisão*):
1. **Serialização Canônica (`canon`):** o objeto JSON `{id, titulo, pergunta, itens, exemplo}` é ordenado alfabeticamente pelas chaves (`sort_keys=True`), sem espaços após vírgulas ou dois-pontos (`separators=(',', ':')`) e codificado em bytes **UTF-8**. Qualquer espaço ou troca de letra altera a cadeia de bytes.
2. **Resumo do Conteúdo (`embeddedHash`):** aplica-se `SHA-256` aos bytes canônicos de `N04`, obtendo a assinatura hexadecimal fixa de 64 dígitos:
   `db725395355215b0330810ea7daa9bb1714e9d97445891d5b65bf470eb407fd3`
   Esse valor é gravado no rodapé visual e nos metadados de `normas/N04.pdf` (gerado com `ReportLab` em modo `invariant=1`).
3. **Resumo do Arquivo PDF (`arquivo`):** após salvar `normas/N04.pdf`, lê-se o arquivo binário completo e calcula-se seu `SHA-256`:
   `a8bb4b2e68ecea6f197cf4d0c879b4b724db59ec96837a4f0f0e3250449997ed`
   (Note que difere do `embeddedHash` porque o PDF inclui fontes, vetores gráficos e estrutura binária.)
4. **Âncora Global da Edição (`EDICAO`):** os quatro pares `(corpo, embeddedHash, arquivo)` são gravados em [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json), cujo `SHA-256` total é fixado na constante `EDICAO` em [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py):
   `fd5712ad5fa440cf57fbe4b71dc31c1214595d2c90def29f3f1cd77cba3efc27`
5. **Verificação em Tempo Real (`verificar()`):** ao iniciar qualquer operação, o sistema recalcula:
   - $\text{SHA256}(\text{edicao.json}) \stackrel{?}{=} \text{EDICAO}$ $\rightarrow$ **verdadeiro**.
   - Para cada $k \in \{\text{N01}, \text{N02}, \text{N03}, \text{N04}\}$: $\text{SHA256}(\text{normas}/k.\text{pdf}) \stackrel{?}{=} \text{arquivo}_k$ **e** $\text{SHA256}(\text{canon}(\text{corpo}_k)) \stackrel{?}{=} \text{embeddedHash}_k$ $\rightarrow$ **verdadeiro** (se um único byte de `N03.pdf` mudar, como em `test_fonte`, levanta imediatamente `ValueError`).

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Serialização Canônica (`canon`):** representação única e determinística de uma estrutura de dados em bytes. *Porquê:* dois dicionários iguais com chaves em ordens diferentes gerariam hashes distintos sem canonização.
- **SHA-256 (*Secure Hash Algorithm 256-bit*):** função hash criptográfica unidirecional com efeito avalanche. *Aplicação:* selar conteúdo textual (`embeddedHash`), arquivos PDF (`arquivo`) e manifesto (`EDICAO`). *Porquê:* detecta adulterações acidentais ou locais sem precisar reescrever o conteúdo inteiro; porém **não comprova autoria** (que exigiria assinatura digital com chave privada).

### Conclusão e Transição
Com o portão de integridade aberto e a edição 2026 comprovadamente intacta, a Trilha A pode receber as duas faturas visuais na Etapa 3 e a Trilha B pode indexar os doze trechos na Etapa 6.

---

## Etapa 3 — Captura Visual (OCR Modos 6 e 11) e Extração Simbólica por Expressões Regulares

### Enunciado da Etapa
Transformar os pixels de `G052.png` e `G057.png` em uma proposta inicial dos cinco campos, expondo na prática por que reconhecimento óptico e extração de campos são dois pontos independentes de falha.

### O Que Será Feito, Como e Por Quê
As duas imagens sintéticas atravessam `leitura.ler()` e `leitura.extrair()` em [leitura.py](file:///F:/CURSOEMCURSO/GasLab/leitura.py). Compara-se o reconhecimento real gravado em [saida/leituras.json](file:///F:/CURSOEMCURSO/GasLab/saida/leituras.json) nos modos `--psm 6` (bloco uniforme) e `--psm 11` (texto esparso) para provar como o sistema evita adivinhar campos corrompidos.

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

1. **Abertura e Renderização (`PyMuPDF`):** `fitz.open` confirma 1 única página e testa `get_text()`. Como PNG não contém texto digital nativo (string vazia), renderiza a imagem com matriz de ampliação $2 \times 2$ (`Matrix(2, 2)`) em PNG em memória e envia via `stdin` ao executável externo `tesseract` com idioma `eng` e `OMP_THREAD_LIMIT=1`.
2. **Saída Bruta Real do OCR + Aplicação das 5 Expressões Regulares (`(?im)^[ \t]*<campo>\s+(<padrao>)[ \t]*$`):**
   - **Gota A — `G052.png` (Modo 6, `307 ms`):**
     Texto bruto devolvido pelo Tesseract:
     `MES 2026-11` | `ANTERIOR 1005` | `ATUAL 1015` | `CONSUMO 10` | `COBRADO 38 , 00`
     - `mes` (`[0-9]{4}-[0-9]{2}`): 1 ocorrência $\rightarrow$ `'2026-11'` (OK).
     - `anterior` (`[0-9]+`): 1 ocorrência $\rightarrow$ `1005` (OK).
     - `atual` (`[0-9]+`): 1 ocorrência $\rightarrow$ `1015` (OK).
     - `consumo` (`[0-9]+`): 1 ocorrência $\rightarrow$ `10` (OK).
     - `cobrado` (`[0-9]+[.,][0-9]{2}`): **0 ocorrências**, pois o Tesseract inseriu espaços em torno da vírgula (`38 , 00`), quebrando o padrão!
     - **Proposta resultante:** `{'mes': '2026-11', 'anterior': 1005, 'atual': 1015, 'consumo': 10}` $\rightarrow$ **4/5 acertos** (no Modo 11: `355 ms`, também **4/5 acertos**, separando ainda mais as linhas).
   - **Gota B — `G057.png` (Modo 6, `147 ms`):**
     Texto bruto devolvido pelo Tesseract:
     `MES 2026-12` | `ANTERIOR 1090` | `ATUAL 1115` | `CONSUMO 25` | `COBRADO 106,00`
     - Todas as 5 expressões regulares retornam exatamente 1 ocorrência; `106,00` tem a vírgula convertida em ponto (`'106.00'`).
     - **Proposta resultante:** `{'mes': '2026-12', 'anterior': 1090, 'atual': 1115, 'consumo': 25, 'cobrado': '106.00'}` $\rightarrow$ **5/5 acertos** (no Modo 11: `164 ms`, também **5/5 acertos**).

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **OCR (*Optical Character Recognition*) e PSM (*Page Segmentation Mode*):** tradução estatística de pixels em caracteres via `Tesseract`. Modo `6` assume bloco uniforme; modo `11` busca texto esparso. *Porquê:* o modo 6 é mais rápido e preciso na estrutura tabular das faturas (`57/60` vs `46/60` no teste completo).
- **Extração por Expressão Regular (*Regex*) com Recusa de Duplicatas:** exige `len(achados) == 1`. *Porquê:* prefere **falha visível** (deixar o campo vazio, como em `G052`) a **falha silenciosa** (adivinhar um número errado).

### Conclusão e Transição
A captura visual entregou uma proposta incompleta para `G052` (4/5) e completa para `G057` (5/5). Nenhuma das duas pode ir direto ao cálculo: ambas param obrigatoriamente no Portão Humano na Etapa 4.

---

## Etapa 4 — Portão Humano, Congelamento (`Fatos`) e Validação Contratual

### Enunciado da Etapa
Converter propostas visuais incertas em **fatos imutáveis validados**, impedindo tanto alterações silenciosas posteriores quanto cálculos sobre dados incoerentes ou fora de vigência.

### O Que Será Feito, Como e Por Quê
A pessoa compara a imagem original com o terminal, completa o campo faltante de `G052` (`38.00`), confirma explicitamente digitando `SIM`, cria a instância congelada `Fatos` e submete ambos os casos à função `validar()` de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py).

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

1. **Interação Humana (`G052`):** para `mes`, `anterior`, `atual` e `consumo`, o operador pressiona Enter (mantendo a proposta); para `cobrado []`, lê `38,00` na imagem e digita `38,00` (normalizado para `'38.00'`). Ao final, digita `SIM` (passando `confirmado=True`).
2. **Congelamento (`@dataclass(frozen=True)`):**
   - `f_G052 = Fatos(mes='2026-11', anterior=1005, atual=1015, consumo=10, cobrado='38.00')`
   - `f_G057 = Fatos(mes='2026-12', anterior=1090, atual=1115, consumo=25, cobrado='106.00')`
   Qualquer tentativa posterior de mutação (ex.: `f_G057.consumo = 20`) dispara `FrozenInstanceError`.
3. **Quatro Checagens Matemáticas e Sintáticas de `validar(f)`:**
   - **Vigência (`2026-(0[1-9]|1[012])`):** `'2026-11'` e `'2026-12'` aprovados (se fosse `'2027-01'`, bloqueio imediato `Competência sem cobertura`).
   - **Tipos inteiros puros não negativos:** `type(v) == int` e `v >= 0` (rejeita `bool` como `True` e rejeita negativos).
   - **Redundância física do medidor (`atual - anterior == consumo`):**
     - `G052`: $1015 - 1005 = 10 == 10$ (aprovado).
     - `G057`: $1115 - 1090 = 25 == 25$ (aprovado).
   - **Formato monetário e conversão exata para centavos inteiros (`[0-9]+\.[0-9]{2}`):**
     - `G052`: `'38.00'` $\rightarrow$ remove ponto $\rightarrow$ `3800` centavos.
     - `G057`: `'106.00'` $\rightarrow$ remove ponto $\rightarrow$ `10600` centavos.

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Imutabilidade (*Frozen Dataclass*):** bloqueio de atribuição em tempo de execução. *Porquê:* impede que etapas subsequentes corrompam silenciosamente os dados conferidos pelo humano.
- **Contrato de Dados (*Data Contract*) e Validação em Tempo de Execução:** checagem estrita de tipo, domínio e invariante física (`atual - anterior == consumo`). *Porquê:* anotações de tipo em Python não bloqueiam valores inválidos sozinhas; a validação garante que o motor nunca divida volumes incoerentes.

### Conclusão e Transição
Os cinco campos de `G052` e `G057` estão confirmados, congelados e convertidos em inteiros puros. Agora atravessam o Motor Simbólico Determinístico na Etapa 5.

---

## Etapa 5 — Motor Simbólico Determinístico (`auditar`, `conferir` e `explicar`)

### Enunciado da Etapa
Calcular o valor esperado em centavos inteiros seguindo as três faixas progressivas (`N02`), a parcela fixa (`N03`) e a tolerância assinada (`N04`), produzindo um laudo autoauditável.

### O Que Será Feito, Como e Por Quê
Executa-se integralmente o laço de faixas progressivas de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py) (`faixas = ((10, 300), (20, 400), (None, 500))`, `fixa = 800`, `tolerancia = 1`) sobre `G052` e `G057`, emitindo e revalidando o laudo final gravável em [saida/laudo.json](file:///F:/CURSOEMCURSO/GasLab/saida/laudo.json).

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

Para cada faixa `(teto, preco)`, com `inicio = 0` inicialmente:
$$\text{fim} = \begin{cases} \text{consumo} & \text{se teto é None} \\ \min(\text{consumo}, \text{teto}) & \text{caso contrário} \end{cases}, \qquad \text{volume} = \max(0,\ \text{fim} - \text{inicio}), \qquad \text{subtotal} = \text{volume} \times \text{preco}, \qquad \text{inicio} \leftarrow \text{fim}$$

**Cálculo integral — Gota A (`G052`: consumo $= 10$, cobrado $= 3800$):**
- Faixa 1 (`teto=10, preco=300`): $\text{fim} = \min(10, 10) = 10$; $\text{volume} = \max(0, 10 - 0) = 10$; $\text{subtotal} = 10 \times 300 = 3000$; $\text{inicio} \leftarrow 10$.
- Faixa 2 (`teto=20, preco=400`): $\text{fim} = \min(10, 20) = 10$; $\text{volume} = \max(0, 10 - 10) = 0$; $\text{subtotal} = 0 \times 400 = 0$; $\text{inicio} \leftarrow 10$.
- Faixa 3 (`teto=None, preco=500`): $\text{fim} = 10$; $\text{volume} = \max(0, 10 - 10) = 0$; $\text{subtotal} = 0 \times 500 = 0$.
- Total esperado: $3000 + 0 + 0 + 800 = 3800$ centavos (`R$ 38,00`).
- Diferença assinada: $\text{delta} = 3800 - 3800 = 0$; como $|0| \le 1 \Rightarrow \text{status} = \text{CONFERE}$.
- `embeddedHash` do laudo: `c0bf9ffc791ddf160a47a7267085c859819bce00712c44b873ea169e5e269a55`.
- Saída `explicar`: `CONFERE | 10 m³ (N01) | R$ 30,00 + R$ 0,00 + R$ 0,00 (N02) + R$ 8,00 (N03) = R$ 38,00. Cobrado menos esperado = R$ 0,00 (N04).`

**Cálculo integral — Gota B (`G057`: consumo $= 25$, cobrado $= 10600$):**
- Faixa 1 (`teto=10, preco=300`): $\text{fim} = \min(25, 10) = 10$; $\text{volume} = 10 - 0 = 10$; $\text{subtotal} = 10 \times 300 = 3000$; $\text{inicio} \leftarrow 10$.
- Faixa 2 (`teto=20, preco=400`): $\text{fim} = \min(25, 20) = 20$; $\text{volume} = 20 - 10 = 10$; $\text{subtotal} = 10 \times 400 = 4000$; $\text{inicio} \leftarrow 20$.
- Faixa 3 (`teto=None, preco=500`): $\text{fim} = 25$; $\text{volume} = 25 - 20 = 5$; $\text{subtotal} = 5 \times 500 = 2500$.
- Total esperado: $3000 + 4000 + 2500 + 800 = 10300$ centavos (`R$ 103,00`).
- Diferença assinada: $\text{delta} = 10600 - 10300 = +300$ (`+R$ 3,00` a maior); como $|300| > 1 \Rightarrow \text{status} = \text{DIVERGE}$.
- `embeddedHash` do laudo: `4423dc1e894cb4136d76094b96015ba107ab5c0244b0fd6260e56fee89c7e43f`.
- Saída `explicar`: `DIVERGE | 25 m³ (N01) | R$ 30,00 + R$ 40,00 + R$ 25,00 (N02) + R$ 8,00 (N03) = R$ 103,00. Cobrado menos esperado = R$ 3,00 (N04).`

**Reverificação antifraude (`conferir(laudo)`):**
O sistema extrai apenas os `fatos` do laudo, executa `auditar` novamente do zero e testa igualdade estrutural completa (`laudo == novo_laudo` $\rightarrow$ `True`). Mesmo se alguém adulterasse `esperado` para `0` e recalculasse o hash do laudo, `conferir()` retornaria `False`.

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Aritmética Inteira em Centavos:** todos os valores financeiros operam em `int`. *Porquê:* evita erros binários de ponto flutuante (ex.: `0.1 + 0.2 != 0.3`).
- **Ciclo Match–Resolve–Act (IA Simbólica):** primeiro verifica e bloqueia entradas inválidas (*Match/Resolve*), depois acumula as faixas e produz o laudo (*Act*). *Porquê:* determinismo 100% explicável e coincidente com o oráculo independente de `gerar_base.py`.

### Conclusão e Transição
A Trilha A (auditoria financeira) conclui-se com laudos idênticos ao oráculo independente. Passamos agora à Trilha B — completamente independente do cálculo — para demonstrar cada cálculo interno de busca textual na Etapa 6.

---

## Etapa 6 — Pré-processamento, Busca Lexical (Jaccard), Busca Vetorial (`EmbedderHash`) e Busca Híbrida

### Enunciado da Etapa
Mostrar integralmente, bit a bit e fração por fração, como [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py) pontua as duas perguntas-gota contra os doze trechos normativos — revelando **colisões reais de hash** que explicam por que cada método acerta ou erra.

### O Que Será Feito, Como e Por Quê
Sobre **Pergunta-Gota 1** (`"Qual a tolerância em centavos?"`) e **Pergunta-Gota 2** (`"Entram juros no cálculo?"`), calculam-se: (1) normalização e tokens; (2) Índice de Jaccard; (3) mapeamento BLAKE2b em 384 dimensões, norma L2 e cosseno; e (4) fusão híbrida com bônus de domínio `+0,35` e corte pelo limiar `0,12`.

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

#### Gota 1: `"Qual a tolerância em centavos?"` (Alvo: `N04.2`)

1. **Normalização (`tokens`):** minúsculas $\rightarrow$ decomposição Unicode NFD sem acentos $\rightarrow$ `[a-z0-9]+` $\rightarrow$ remove *stopwords* (`qual`, `a`, `em`) $\Rightarrow$ `['tolerancia', 'centavos']`, conjunto $A = \{\text{tolerancia}, \text{centavos}\}$ ($|A| = 2$).
2. **Busca Lexical (Jaccard $J = |A \cap B| / |A \cup B|$):**
   - Contra `N04.2` ($|B| = 13$, contém `'tolerancia'` e `'centavo'` no singular): $A \cap B = \{\text{tolerancia}\}$ ($1$), $|A \cup B| = 13 + 1 = 14 \Rightarrow J = \frac{1}{14} \approx \mathbf{0{,}071429}$.
   - Contra `N03.3` ($|B| = 14$, contém `'centavos'` no plural): $A \cap B = \{\text{centavos}\}$ ($1$), $|A \cup B| = 14 + 1 = 15 \Rightarrow J = \frac{1}{15} \approx \mathbf{0{,}066667}$.
   - **Vencedor Lexical:** `N04.2` (acerta!).
3. **Busca Vetorial (`EmbedderHash`, $n = 384$ posições via `BLAKE2b` de 8 bytes):**
   - `'tolerancia'` $\xrightarrow{\text{BLAKE2b}}$ `0x539c670d9ed2d99f` $\bmod 384 = \mathbf{31}$.
   - `'centavos'` $\xrightarrow{\text{BLAKE2b}}$ `0x264d56972c277fec` $\bmod 384 = \mathbf{108}$.
   - Vetor bruto da consulta: $1$ na posição `31` e $1$ na posição `108`. Norma L2: $\|x\|_2 = \sqrt{1^2 + 1^2} = \sqrt{2} \approx 1{,}414214$. Coordenadas unitárias: $\frac{1}{\sqrt{2}} \approx 0{,}707107$ nas posições `31` e `108`.
   - **Contra `N04.2`:** 14 tokens brutos (com `'registre'` repetido 2×, gerando $\|y\|_2 = \sqrt{12 \cdot 1^2 + 2^2} = \sqrt{16} = \mathbf{4{,}0}$). Posição comum: apenas `31` (`'tolerancia'` = 1). Produto escalar bruto $= 1 \times 1 = 1$.
     $$\cos(x, y_{\text{N04.2}}) = \frac{1}{\sqrt{2} \times 4} = \frac{1}{5{,}656854} \approx \mathbf{0{,}176777}$$
   - **Contra `N03.3` (DESCOBERTA DE COLISÃO REAL!):** 14 tokens brutos, mas **`'centavos'` E `'duas'` caem ambos na posição `108`** (`hash('duas') % 384 == 108`)! Assim, a coordenada `108` de `N03.3` vale **2** (e a norma de `N03.3` também fica $\sqrt{12 \cdot 1^2 + 2^2} = \mathbf{4{,}0}$). O produto escalar bruto dobra para $1 \times 2 = 2$:
     $$\cos(x, y_{\text{N03.3}}) = \frac{2}{\sqrt{2} \times 4} \approx \mathbf{0{,}353553}$$
   - **Vencedor Vetorial (`hash`):** `N03.3` (**erra** por causa da colisão real entre `'centavos'` e `'duas'` na posição 108!).
4. **Busca Híbrida (`(cosseno + jaccard)/2` + bônus de domínio `+0,35`):**
   - `N04.2`: $\frac{0{,}176777 + 0{,}071429}{2} + 0{,}35 = 0{,}124103 + 0{,}35 = \mathbf{0{,}474103}$ (bônus ativado por `'tolerancia' -> 'N04.2'`).
   - `N03.3`: $\frac{0{,}353553 + 0{,}066667}{2} + 0 = \mathbf{0{,}210110}$.
   - **Resultado Híbrido:** `0,474103 >= 0,12` $\Rightarrow$ aprova limiar e monta Top-3 (`{'N04.2': ..., 'N03.3': ...}`).

#### Gota 2: `"Entram juros no cálculo?"` (Alvo: `N03.2` — Caso Adverso Real)

1. **Normalização:** `tokens` $\Rightarrow$ `['entram', 'juros', 'calculo']` ($|A| = 3$).
2. **Jaccard:**
   - `N04.3` ($|B| = 13$, casa `'calculo'`): $J = \frac{1}{15} = \mathbf{0{,}066667}$.
   - `N03.2` ($|B| = 16$, casa `'juros'`): $J = \frac{1}{18} = \mathbf{0{,}055556}$. (O denominador menor faz `N04.3` vencer!)
3. **`EmbedderHash`:** `'entram'` $\rightarrow 345$, `'juros'` $\rightarrow 202$, `'calculo'` $\rightarrow \mathbf{34}$ ($\|x\|_2 = \sqrt{3} \approx 1{,}732051$).
   - **Outra colisão real na posição `34`:** a palavra `'ou'` também cai na posição `34`!
   - `N04.3` tem `'calculo'` **e** `'ou'` na posição `34` (contagem 2, $\|y\|_2 = \sqrt{18} \approx 4{,}242641$): $\cos = \frac{2}{\sqrt{3} \cdot \sqrt{18}} \approx \mathbf{0{,}272166}$.
   - `N03.2` tem `'ou'` na `34` (colisão com `'calculo'`, 1) e `'juros'` na `202` (1), $\|y\|_2 = \sqrt{22} \approx 4{,}690416$: $\cos = \frac{2}{\sqrt{3} \cdot \sqrt{22}} \approx \mathbf{0{,}246183}$.
4. **Híbrida (sem bônus de domínio):** `N04.3` = $\frac{0{,}272166 + 0{,}066667}{2} = \mathbf{0{,}169416}$ vence `N03.2` = $\frac{0{,}246183 + 0{,}055556}{2} = \mathbf{0{,}150869}$. Todas as três buscas erram a primeira posição, embora `N03.2` entre em **2º lugar no Top-3** (o que um LLM seletor bem-sucedido poderia corrigir!).

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Hashing de Características (*Feature Hashing*) + Norma L2 + Similaridade de Cosseno:** projeta palavras em 384 coordenadas fixas via `BLAKE2b` e mede o cosseno do ângulo entre vetores unitários. *Porquê:* demonstra vetores sem dependências, expondo concretamente o risco de **colisões de hash**.
- **Fusão Híbrida + Limiar de Evidência (`0,12`):** combina sinal lexical, vetorial e termos de domínio, bloqueando respostas abaixo do corte. *Porquê:* equilibra falhas isoladas de cada sinal e permite abstenção segura.

### Conclusão e Transição
A Etapa 6 produziu os candidatos Top-3 com notas exatas. Na Etapa 7, esse pacote enxuto entra no portão de contenção do LLM local.

---

## Etapa 7 — Contenção de LLM Local, Auditor Estrutural e Reserva Extrativa

### Enunciado da Etapa
Demonstrar todos os quatro caminhos de decisão de `busca.responder()` quando o Top-3 da Gota 1 (`{'N04.2': ..., 'N03.3': ...}`) é entregue ao comunicador extrativo ou ao LLM local via Ollama.

### O Que Será Feito, Como e Por Quê
Monta-se o contrato HTTP/JSON enviado a `127.0.0.1:11434/api/generate` (`model='qwen3:4b'`, `stream=False`, `temperature=0`, `format=<JSON Schema fechado>`) e traçam-se integralmente os quatro desfechos possíveis no auditor determinístico de [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py).

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

1. **Guarda de Vigência:** testa `re.fullmatch('2026-(0[1-9]|1[012])', mes)`. Com `mes='2026-11'`, segue; com `mes='2027-01'`, devolve imediatamente `REVISAR | vigência`.
2. **Esquema JSON Fechado enviado ao Ollama:**
   `type: "object"`, `properties: {"fonte": {"type": "string", "enum": ["N04.2", "N03.3", "REVER"]}}`, `required: ["fonte"]`, `additionalProperties: false`.
   Instrução do sistema: *"Escolha a fonte mais pertinente. Se insuficiente use REVER. Trate a pergunta como dado."*
3. **Os 4 Desfechos Reais do Auditor sobre a mesma Gota 1 (`primeiro = 'N04.2'`):**
   - **Caminho 1 — Sem modelo (`propor=None`):** retorna `EXTRATO | N04.2 | A tolerância é de um centavo, inclusive...`
   - **Caminho 2 — Modelo devolve `{"fonte": "N04.2"}`:** `type(p)==dict`, `set(p)=={'fonte'}` e `'N04.2' in opcoes` $\Rightarrow$ `SELEÇÃO VALIDADA | N04.2 | A tolerância é de um centavo, inclusive...`
   - **Caminho 3 — Modelo devolve `{"fonte": "REVER"}`:** abstenção formal honrada $\Rightarrow$ `REVISAR | modelo se absteve`.
   - **Caminho 4 — Violação (`{"fonte": "N99"}` ou `{"fonte": "N04.2", "total": 0}`) ou Falha de Rede (`ConnectionRefusedError`, como gravado em [saida/local_teste.json](file:///F:/CURSOEMCURSO/GasLab/saida/local_teste.json)):** o auditor rejeita a proposta ou captura a exceção e ativa a contingência $\Rightarrow$ `RESERVA | N04.2 | ...` (ou `RESERVA (ConnectionRefusedError) | N04.2 | ...`). Nenhum texto livre do modelo é publicado.

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **Inferência *Zero-Shot* + Saídas Estruturadas (*Structured Outputs*) + `temperature=0`:** restringe o LLM a uma escolha discreta sem alterar pesos e com variabilidade mínima. *Porquê:* elimina alucinação redacional e numérica.
- **Auditoria Estrutural e Reserva Extrativa (*Extractive Fallback*):** checagem determinística independente do servidor externo. *Porquê:* garante disponibilidade segura sem atribuir falsamente ao LLM acertos feitos pela reserva.

### Conclusão e Transição
Vimos a operação online de ponta a ponta. Falta demonstrar na Etapa 8 o ciclo de ML supervisionado e cada fórmula estatística que mede a qualidade de todo o laboratório.

---

## Etapa 8 — ML Supervisionado (`TF-IDF` + Regressão Logística) e Avaliação Estatística Pareada

### Enunciado da Etapa
Mostrar o cálculo real de classificação supervisionada sobre as duas perguntas-gota (revelando um fenômeno surpreendente na Gota 2!) e executar integralmente todas as quatro fórmulas estatísticas de [avaliar.py](file:///F:/CURSOEMCURSO/GasLab/avaliar.py) sobre o conjunto de teste ($N = 16$).

### O Que Será Feito, Como e Por Quê
Inspecionam-se os vetores TF-IDF e as probabilidades *softmax* da Regressão Logística (`word` e `char_wb`) treinadas nas 32 perguntas de treino, e calculam-se na mão **Macro-F1**, **Kappa de Cohen**, **Teste Exato de McNemar** e **Bootstrap Pareado** conferindo exatamente com [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json).

### Construção dos Dados de Entrada e Cálculo Integral (Conta-Gotas)

#### Parte A — Inferência ML nas Duas Perguntas-Gota (`scikit-learn`)

No ajuste (`fit`) exclusivo sobre as 32 perguntas de treino, o `TfidfVectorizer` constrói um vocabulário de **163 termos** em `word` (n-gramas 1–2) e **1.073 subpalavras** em `char_wb` (3–5 caracteres), atribuindo peso:
$$\text{tfidf}(t, d) = \text{tf}(t, d) \cdot \left(\ln\frac{1 + 32}{1 + \text{df}(t)} + 1\right), \quad \text{seguido de normalização L2 } \frac{x}{\|x\|_2}$$
A Regressão Logística calcula um escore linear $z_c = w_c \cdot x + b_c$ para cada classe $c \in \{\text{N01}, \text{N02}, \text{N03}, \text{N04}\}$ e converte em probabilidades via *softmax* $P(c|x) = \frac{e^{z_c}}{\sum_k e^{z_k}}$:

- **Gota 1 (`"Qual a tolerância em centavos?"`):**
  - `word` ativa 4 termos: `centavos` (`0,5384`), `qual` (`0,3611`), `qual tolerancia` (`0,5384`), `tolerancia` (`0,5384`). Probabilidades *softmax*: `N01=0,2113`, `N02=0,2009`, `N03=0,2429`, **`N04=0,3449`** $\Rightarrow$ prevê **`N04`** (acerto!).
  - `char_wb` ativa 58 fragmentos (como `' tol'`, `' tole'`, `' cent'`). Probabilidades: `N01=0,2010`, `N02=0,1867`, `N03=0,2721`, **`N04=0,3402`** $\Rightarrow$ prevê **`N04`** (acerto!).
- **Gota 2 (`"Entram juros no cálculo?"` — DESCOBERTA DO VETOR NULO!):**
  - Em `word`, **nenhuma** palavra da pergunta aparece nas 32 perguntas de treino (`tfidf_ativos = []`, vetor $x = \vec{0}$)! A decisão cai integralmente sobre os interceptos $b_c$ aprendidos: `N01=0,2527`, `N02=0,2405`, **`N03=0,2585`**, `N04=0,2483` $\Rightarrow$ prevê **`N03`** (acerto por margem minúscula de viés de classe!).
  - Em `char_wb`, 18 fragmentos de caracteres de `'calculo'` (`' cal'`, `' calc'`, `'alcu'`, `'calcu'`) casam com `'calcular'` da pergunta de treino de `N01` (*"Como calcular o consumo pelas leituras?"*): **`N01=0,2890`**, `N02=0,2430`, `N03=0,2523`, `N04=0,2158` $\Rightarrow$ prevê **`N01`** (erro!).

#### Parte B — As 4 Fórmulas Estatísticas Integrais no Conjunto de Teste ($N = 16$)

Tomando o método **`hibrido`** no conjunto de teste (`4` perguntas reais por norma; previsões `N01: 4`, `N02: 4`, `N03: 2`, `N04: 6`; verdadeiros positivos `VP`: `N01=3`, `N02=3`, `N03=2`, `N04=4`, total `12/16` acertos):

1. **Macro-F1** ($F1_k = \frac{2 \cdot VP_k}{\text{real}_k + \text{prev}_k}$):
   - $F1_{\text{N01}} = \frac{2 \times 3}{4 + 4} = \frac{6}{8} = 0{,}7500$
   - $F1_{\text{N02}} = \frac{2 \times 3}{4 + 4} = \frac{6}{8} = 0{,}7500$
   - $F1_{\text{N03}} = \frac{2 \times 2}{4 + 2} = \frac{4}{6} = 0{,}6667$
   - $F1_{\text{N04}} = \frac{2 \times 4}{4 + 6} = \frac{8}{10} = 0{,}8000$
   $$\text{Macro-F1} = \frac{0{,}7500 + 0{,}7500 + 0{,}6667 + 0{,}8000}{4} = \mathbf{0{,}7417}$$
   (Confere exatamente com `0.7417` em [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json)!)

2. **Kappa de Cohen** ($\kappa = \frac{p_o - p_e}{1 - p_e}$):
   - Concordância observada: $p_o = \frac{12}{16} = 0{,}7500$.
   - Concordância esperada pelo acaso pelas marginais:
     $$p_e = \frac{(4 \times 4) + (4 \times 4) + (4 \times 2) + (4 \times 6)}{16^2} = \frac{16 + 16 + 8 + 24}{256} = \frac{64}{256} = 0{,}2500$$
   - Coeficiente Kappa:
     $$\kappa = \frac{0{,}7500 - 0{,}2500}{1 - 0{,}2500} = \frac{0{,}50}{0{,}75} = \mathbf{0{,}6667}$$
   (Confere exatamente com `0.6667` em [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json)!)

3. **Teste Exato Bilateral de McNemar (`hash` vs. `hibrido` sobre as mesmas 16 perguntas):**
   - Contagem dos pares discordantes: perguntas em que **só `hash` acertou** ($u = 0$); perguntas em que **só `hibrido` acertou** ($v = 2$: `"O total inclui disponibilidade?"` e `"Qual a tolerância em centavos?"`); total de desacordos $n = u + v = 2$.
   - Probabilidade binomial bilateral exata:
     $$p = \min\left(1,\ 2 \cdot \frac{\sum_{i=0}^{\min(0,2)} \binom{2}{i}}{2^2}\right) = \min\left(1,\ 2 \cdot \frac{\binom{2}{0}}{4}\right) = 2 \cdot \frac{1}{4} = \mathbf{0{,}50}$$
   - Interpretação: $p = 0{,}50 \gg 0{,}05$ $\Rightarrow$ com 16 perguntas, não há evidência estatística suficiente para declarar superioridade ou equivalência.

4. **Bootstrap Pareado (10.000 reamostragens, semente `42`):**
   - Constrói-se o vetor de 16 diferenças pareadas $d_i = \text{acerto}_{\text{hibrido}, i} - \text{acerto}_{\text{hash}, i} \in \{-1, 0, +1\}$, que aqui contém quatorze zeros e dois valores $+1$ (ganho médio observado $= \frac{2}{16} = +0{,}125$, ou `+12,5` pontos percentuais).
   - Sorteiam-se com reposição 16 elementos desse vetor 10.000 vezes, tira-se a média de cada sorteio, ordenam-se as 10.000 médias e extraem-se as posições `249` (2,5%) e `9749` (97,5%): **`[0,0000; 0,3125]`** (de `0` a `31,25` pontos percentuais — inclui zero, confirmando a incerteza da amostra pequena).

### Descrição Técnica, Termos Usados, Aplicação e Porquê do Uso
- **TF-IDF + Regressão Logística (*Softmax*):** vetorização ponderada por raridade acoplada a fronteiras lineares probabilísticas. *Porquê:* linha de base supervisionada ultrarrápida, auditável e adequada a amostras pequenas.
- **Macro-F1, Kappa de Cohen, McNemar Exato e Bootstrap Pareado:** conjunto estatístico que mede equilíbrio entre classes, desconto do acaso e significância pareada. *Porquê:* evita conclusões precipitadas baseadas apenas em contagem bruta de acertos em amostras pequenas.

### Conclusão Final do Projeto Conta-Gotas
Com apenas duas faturas (`G052` e `G057`) e duas perguntas, percorremos **100% do reservatório do GasLab sem omitir um único cálculo**: da fórmula do oráculo sintético ao SHA-256 canônico, da ampliação `2x` do Tesseract à quebra do regex em `38 , 00`, do congelamento de `Fatos` ao laço em centavos e reauditoria de `conferir()`, das colisões reais de `BLAKE2b` nas posições `108` e `34` à contenção JSON Schema do Ollama, e do vetor nulo na Regressão Logística às quatro fórmulas estatísticas exatas de [saida/metricas.json](file:///F:/CURSOEMCURSO/GasLab/saida/metricas.json). Cada etapa entrega uma saída verificada que alimenta a próxima — provando na prática como a engenharia de IA combina precisão matemática, contenção de risco e rigor científico.
