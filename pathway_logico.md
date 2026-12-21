# Caminho lógico do GasLab: roteiro descritivo de ponta a ponta

Este roteiro explica, em ordem de uso, o que cada parte do GasLab faz, onde os arquivos ficam, quais tecnologias participam e para que servem os comandos. O projeto é um laboratório didático com dados fictícios: ele demonstra como conferir uma fatura simulada de gás, pesquisar trechos de regras e avaliar formas de leitura e classificação. Não foi feito para validar cobranças reais.

## 1. Onde começar e qual é o percurso

Abra a pasta raiz `F:\CURSOEMCURSO\GasLab` no Visual Studio Code e use o terminal nessa mesma pasta. O caminho principal é: ler as instruções em `README.md`; entender as regras em `normas\` e `edicao.json`; usar o exemplo integrado ou uma imagem de fatura; conferir os campos; calcular o valor no motor; guardar o laudo em `saida\`; pesquisar perguntas nos textos normativos; e, se desejado, executar testes e experimentos de avaliação. Python é a linguagem que conecta essas etapas. JSON e JSONL guardam os dados estruturados, PDF guarda as normas e faturas de exemplo, e PNG guarda as imagens usadas no experimento de OCR.

O fluxo de uma fatura é intencionalmente supervisionado: os campos podem ser extraídos de uma imagem, mas uma pessoa deve compará-los com a imagem e confirmar antes do cálculo. O programa então verifica a edição normativa, aplica as faixas e registra a diferença entre o valor cobrado e o esperado. Separadamente, `busca.py` localiza trechos que respondem perguntas; a busca não define os valores do cálculo.

## 2. Preparar o Python e as ferramentas

No terminal do Visual Studio Code, `python --version` permite conferir qual instalação de Python será usada. O projeto recomenda Python 3.12. Para criar um ambiente isolado dentro da raiz, use `python -m venv .venv`; isso cria a pasta `.venv` sem alterar a instalação geral do computador. No Windows, instale as dependências nesse ambiente com `.venv\Scripts\python.exe -m pip install -r requirements.txt`. Assim, os pacotes usados pelo laboratório ficam associados ao projeto.

O arquivo `requirements.txt` é a lista dessas dependências: PyMuPDF abre e renderiza PDFs; scikit-learn oferece vetorização TF-IDF e regressão logística para os experimentos; Pillow cria e trata imagens sintéticas; ReportLab publica as normas em PDF; ipykernel permite selecionar o ambiente no Jupyter; e ipywidgets fornece controles interativos opcionais no notebook. O núcleo de cálculo e os testes usam principalmente a biblioteca padrão do Python, mas os experimentos e a leitura de documentos dependem dos pacotes correspondentes.

Para reconhecer texto em imagens escaneadas, o projeto também pode usar o Tesseract OCR, instalado separadamente do `requirements.txt`. Instale o programa Tesseract para Windows, inclua a pasta do executável no `PATH` do sistema e confira o idioma com `tesseract --list-langs`. O fluxo descrito espera o idioma `eng`, pois as faturas artificiais usam rótulos sem acentos. PyMuPDF tenta primeiro extrair texto digital já presente no PDF; o Tesseract entra quando a página não contém texto útil e precisa ser reconhecida a partir de pixels.

## 3. Conhecer as regras e sua edição

A pasta `normas\` contém `N01.pdf`, `N02.pdf`, `N03.pdf` e `N04.pdf`. `N01.pdf` descreve medição, leituras, consumo e vigência em 2026; `N02.pdf` descreve as faixas progressivas; `N03.pdf` descreve a parcela fixa e a composição do total; e `N04.pdf` explica tolerância, divergência e revisão humana. São documentos fictícios, preparados para o exercício.

O arquivo `edicao.json` contém a versão estruturada dessas quatro normas: identificadores, títulos, itens, exemplos e resumos criptográficos. O programa compara os resumos antes de usar as regras, para detectar alterações não acompanhadas de revisão. Os resumos são verificações de integridade da edição local; não comprovam autoria nem substituem uma assinatura digital.

`normas.py` é o publicador usado para gerar os quatro PDFs e reconstruir `edicao.json`. Ele usa ReportLab para montar as páginas e SHA-256, por meio de `hashlib`, para calcular os resumos. É uma ferramenta de manutenção, não uma etapa habitual do uso. Executá-lo substitui os PDFs e o manifesto; como a referência da edição também está fixada em `motor.py`, uma nova edição exige revisão humana e atualização coordenada dessa referência. Não execute esse publicador para contornar uma falha de integridade.

## 4. Entender o motor antes de calcular

`motor.py` é o núcleo do cálculo. A classe imutável `Fatos` representa os cinco campos de uma conta: mês, leitura anterior, leitura atual, consumo declarado e valor cobrado. A validação exige competência de 2026, valores coerentes, leitura atual menos anterior igual ao consumo e valor monetário com duas casas decimais. O parâmetro `confirmado=True` expressa que os campos foram revisados; sem essa confirmação o motor interrompe a operação.

No mesmo arquivo, `Regras` registra as três faixas progressivas em centavos e a parcela fixa. O motor valida a edição por meio das funções de `normas.py`, distribui o consumo pelas faixas, calcula cada subtotal, soma a parcela fixa e compara o total esperado com o valor cobrado. O resultado preserva a diferença com sinal, marca `CONFERE` quando a diferença absoluta é de até um centavo e `DIVERGE` quando ultrapassa essa tolerância. A função de conferência reexecuta o cálculo para verificar se um laudo corresponde aos fatos e às regras atuais.

Sem argumentos, `motor.py` usa o exemplo embutido: leituras 120 e 145, consumo declarado de 25 m³ e cobrança de R$ 106,00. A conta esperada é R$ 30,00 pelos primeiros 10 m³, R$ 40,00 pelos 10 seguintes, R$ 25,00 pelos 5 acima de 20 m³ e R$ 8,00 fixos, totalizando R$ 103,00. A diferença é R$ 3,00 a maior, portanto o resultado é `DIVERGE`.

## 5. Executar primeiro o percurso essencial

O comando `python motor.py` roda o exemplo sem OCR, imprime a explicação da conta e grava o laudo em `saida\laudo.json`. Para usar o Python do ambiente criado, o equivalente é `.venv\Scripts\python.exe motor.py`. O laudo conserva os fatos, as parcelas, o total esperado, a diferença, o estado e as referências da edição normativa.

O comando `python busca.py "Qual a tolerância em centavos?"` faz uma busca de trechos nas normas e imprime a evidência selecionada. As aspas mantêm a pergunta inteira como um único argumento do terminal. Essa consulta é independente do cálculo da fatura: ela procura conteúdo normativo e não altera `saida\laudo.json`.

O comando `python -m unittest -v` procura e executa os testes automatizados, mostrando cada teste e seu resultado. `test_lab.py` verifica limites entre faixas, tolerância em centavos, entradas inválidas, confirmação, imutabilidade dos fatos, integridade das fontes, consistência do laudo, extração, vetores, reserva, abstenção e resposta simulada do serviço local. Os testes não precisam de um Ollama ativo; a comunicação local é simulada nos casos pertinentes.

## 6. Ler uma imagem ou um PDF de fatura

`leitura.py` implementa a leitura experimental. A função `ler` usa PyMuPDF para abrir uma página e extrair texto nativo. Quando a página não tem texto, renderiza a página com ampliação e chama o executável Tesseract via subprocesso. A função `extrair` procura os campos esperados por meio de expressões regulares; campos ausentes ou duplicados não são preenchidos automaticamente. Os modos de segmentação 6 e 11 do Tesseract são comparados na avaliação em lote.

Com Tesseract e suas dependências disponíveis, `python motor.py base\teste\G052.png` abre uma imagem por meio do fluxo de leitura, imprime o texto detectado e os campos propostos e pede que a pessoa revise cada valor. Pressionar Enter mantém a proposta apresentada; digitar uma correção substitui aquele valor. O cálculo só continua quando a pessoa digita `SIM` na confirmação final. Também se pode usar um dos PDFs de exemplo, como `python motor.py base\teste\G049.pdf`; os PDFs do conjunto são cópias em formato de documento de imagens já presentes, não contas adicionais.

`python leitura.py` percorre as imagens catalogadas em `base\rotulos.jsonl`, testa os modos OCR 6 e 11 e salva os textos brutos, campos extraídos, tempos e acertos em `saida\leituras.json`. Também imprime um resumo por grupo e modo em `saida\ocr.txt`. Essa execução em lote é experimental: não confirma dados nem cria laudos. Ela regrava os arquivos de resultado correspondentes.

## 7. Entender as bases de imagens e rótulos

`base\rotulos.jsonl` contém 60 registros em formato JSON Lines, um por imagem. Cada linha aponta para o arquivo, grupo, características da imagem e fatos corretos, além do valor esperado, diferença e estado de referência. `gerar_base.py` cria esse conjunto artificial com Pillow e grava novamente as imagens e o arquivo de rótulos. Ele distribui 36 exemplos para treino, 12 para validação e 12 para teste.

Em `base\treino\`, as imagens são `G001.png` até `G036.png`; os documentos PDF duplicados de algumas delas são `G001.pdf`, `G013.pdf` e `G025.pdf`. Em `base\validacao\`, existem `G037.png` até `G048.png`, com `G037.pdf` como cópia em PDF. Em `base\teste\`, existem `G049.png` até `G060.png`, com `G049.pdf` como cópia em PDF. Os PNG variam layout e qualidade, como inclinação e redução de tamanho. Quando um PDF repete a imagem PNG de mesmo código, ele serve para testar o caminho de leitura de PDF, e não deve ser contado como uma amostra independente.

`gerar_base.py` é opcional e substitui arquivos da base artificial. Use-o apenas para recriar o experimento, sabendo que resultados existentes podem deixar de corresponder à nova base. Ele não é necessário para executar o exemplo normal nem para estudar os arquivos já fornecidos.

## 8. Fazer perguntas e recuperar trechos

`perguntas.txt` contém perguntas artificiais organizadas em quatro linhas, uma para cada norma; a barra vertical separa as perguntas individuais. Há 16 perguntas por norma, totalizando 64. `avaliar.py` interpreta a posição de cada pergunta para separar treino, validação e teste: oito perguntas por norma para treino, quatro para validação e quatro para teste.

`busca.py` verifica a edição, divide cada item normativo em trechos identificados como `N01.1` ou `N04.2`, normaliza palavras e compara a consulta com os trechos. A comparação lexical usa Jaccard; `EmbedderHash` distribui as palavras em um vetor de tamanho 384 usando BLAKE2b e compara os vetores por cosseno; a modalidade híbrida combina essas pontuações e aplica alguns termos de domínio explicitamente mapeados a itens normativos. A pontuação é uma medida de ordenação, não uma probabilidade de acerto.

Por padrão, a busca responde com um trecho literal verificado no conjunto local ou pede revisão quando a evidência é insuficiente. Sua resposta opcional via modelo não pode escrever a explicação livremente: o modelo propõe apenas uma chave de fonte entre as opções apresentadas ou se abstém, e o programa valida a chave antes de citar o texto local.

## 9. Avaliar os métodos e treinar classificadores

`avaliar.py` é o experimento de classificação. Ele monta a separação de perguntas, cria classificadores TF-IDF com scikit-learn — um por palavras e outro por fragmentos de caracteres — e compara esses resultados com as buscas lexical, hash e híbrida. Também confere o cálculo das 60 faturas rotuladas contra o motor. A execução grava previsões em `saida\perguntas.json` e métricas em `saida\metricas.json`.

Execute o experimento com `.venv\Scripts\python.exe avaliar.py` depois de instalar as dependências. O treinamento ocorre novamente nessa execução e substitui os dois arquivos de avaliação correspondentes. `doc\resultados.md` interpreta medições já documentadas e alerta sobre limites do conjunto artificial; métricas de uma execução não devem ser tratadas como garantia de desempenho em faturas reais.

## 10. Usar Ollama localmente, se desejar

O experimento opcional de modelo de linguagem usa o Ollama instalado e em execução no próprio computador. `ollama list` mostra os modelos disponíveis. Se houver, por exemplo, `qwen3:4b`, o comando `python busca.py "Qual a tolerância em centavos?" --modelo qwen3:4b` pede ao serviço local que escolha uma fonte entre os trechos recuperados. Essa etapa requer que o servidor local do Ollama esteja acessível; o nome do modelo deve corresponder a um que esteja instalado.

Depois de gerar `saida\perguntas.json` com `avaliar.py`, os comandos `python comparar_local.py qwen3:4b validacao` e `python comparar_local.py qwen3:4b teste` comparam a resposta extrativa com a seleção pelo modelo em cada grupo e gravam `saida\local_validacao.json` e `saida\local_teste.json`. Os arquivos já existentes registram tentativas com `qwen3:4b`, mas as chamadas ao modelo aparecem como reserva por conexão recusada; isso não é uma avaliação de inferência bem-sucedida e não demonstra contribuição do modelo. Se Ollama não estiver disponível, não atribua acertos da resposta de reserva ao modelo.

`comparar_local.py` aceita apenas os grupos `validacao` ou `teste`, exige que as previsões de `avaliar.py` já existam e mede acerto, reserva, revisão e tempo. Use dados fictícios e não envie faturas ou informações pessoais ao serviço.

## 11. Percorrer o caderno interativo

`Laboratorio.ipynb` é um notebook Jupyter para abrir no Visual Studio Code com a extensão Jupyter e o kernel Python do projeto. Execute as células do laboratório principal na ordem: visualizar o exemplo; observar a leitura imperfeita de G052; testar a imutabilidade e a validação; comparar resumos; examinar as parcelas; simular valores; observar colisões de vetores; comparar rankings; provocar respostas inválidas e abstenções; ler métricas; e, opcionalmente, repetir o treinamento ou chamar Ollama.

As células finais, depois do laboratório principal, são exercícios adicionais de Python sobre busca do menor elemento, ordenação por seleção, recursão e funções de saudação. Elas não participam do motor de gás nem da avaliação descrita acima. Em particular, duas células intermediárias contêm exemplos de busca pela chave com sintaxe incompleta; não execute o notebook inteiro de uma só vez esperando que todas as células sejam válidas. A última célula de busca pela chave apresenta uma versão executável do exercício.

## 12. O papel de cada documento de apoio

`README.md` é a porta de entrada: descreve a instalação, os comandos rápidos, o OCR, a busca e os experimentos opcionais. A pasta `doc\` amplia os conceitos em sequência. `00.md` apresenta o mapa geral; `01.md` explica medições e perguntas; `02.md` trata de leitura de páginas e OCR; `03.md` aborda o contrato dos fatos e a imutabilidade; `04.md` explica integridade e versões; `05.md` acompanha o cálculo progressivo; `06.md` apresenta o vetor `EmbedderHash`; `07.md` explica pesquisa e evidência; `08.md` descreve os limites do modelo de linguagem; `09.md` explica a coordenação e auditoria; `10.md` trata de treinamento e avaliação. `referencias.md` reúne glossário e leituras técnicas; `resultados.md` interpreta os resultados experimentais fornecidos.

## 13. Ler os arquivos de saída

A pasta `saida\` guarda exemplos de resultados e arquivos que alguns comandos atualizam. `laudo.json` é o cálculo do exemplo e contém os cinco fatos, as parcelas, o total, a diferença, o estado e hashes de referência. `leituras.json` contém leituras OCR individuais dos três grupos e dos dois modos de segmentação. `ocr.txt` guarda o resumo agregado dessas leituras. `perguntas.json` contém as 64 perguntas, grupo de avaliação e previsões dos métodos.

`metricas.json` guarda acertos, F1 macro, Kappa e a comparação pareada das buscas na validação e no teste, além da conferência das faturas estruturadas. `local_validacao.json` e `local_teste.json` guardam as comparações locais entre extração e tentativa de seleção por Ollama, incluindo estado de reserva/revisão e duração. `testes.txt` é um registro textual dos resultados dos testes automatizados já executados; para testar o estado atual do código, rode novamente `python -m unittest -v`.

## 14. Sequência recomendada até o final

Para um primeiro percurso, comece lendo `README.md`, este roteiro e `doc\00.md` a `doc\05.md`. Confira as quatro normas e calcule à mão o exemplo. No terminal da raiz, execute `python motor.py`, depois `python busca.py "Qual a tolerância em centavos?"` e `python -m unittest -v`. Em seguida, abra o notebook e acompanhe as células do laboratório principal até as métricas.

Para explorar imagens, instale e confira o Tesseract, examine `base\teste\G052.png`, execute `python motor.py base\teste\G052.png` e revise os valores visualmente. Para repetir a leitura em lote, execute `python leitura.py`. Para repetir a classificação, instale as dependências e execute `.venv\Scripts\python.exe avaliar.py`. Por último, leia `doc\resultados.md` e inspecione as saídas correspondentes. Apenas se quiser testar a seleção opcional por linguagem local, inicie Ollama, confirme o modelo com `ollama list` e execute os dois comandos de `comparar_local.py`.

Ao terminar, diferencie sempre três resultados: a leitura automática é uma proposta que precisa de conferência; o cálculo é determinístico para fatos confirmados e uma edição verificada; a busca ou a seleção por modelo ajuda a localizar evidência, mas não substitui as regras, a validação nem a revisão humana.
