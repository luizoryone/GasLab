# Gás Lab · Como limitar um modelo de linguagem

Uma família recebeu uma fatura de R$ 106,00. O medidor avançou de 120 para 145 m³. A cobrança confere? Resolva com as [quatro normas](normas/) de uma concessionária fictícia, depois execute o laboratório. Toda a operação é residencial, com volumes inteiros e vigência em 2026. Não use para conferir cobranças reais.

## Primeiro contato em cinco minutos

1. Extraia a pasta inteira e abra **GasLab** no Visual Studio Code. Use Python 3.12. Abra o terminal na pasta que contém este arquivo.
2. Execute o bloco abaixo. O exemplo já foi conferido e não precisa de instalações adicionais.
3. Abra [o guia](doc/00.md) na prévia Markdown com Ctrl+Shift+V. Abra [o caderno](Laboratorio.ipynb) na extensão Jupyter, selecione o interpretador e execute de cima para baixo.
4. Veja [as medições e a escolha dos modelos](doc/resultados.md) antes de alterar as regras.

```powershell
python motor.py
python busca.py "Qual a tolerância em centavos?"
python -m unittest -v
```

O primeiro comando escreve em [laudo.json](saida/laudo.json). Confira 10 × 3 + 10 × 4 + 5 × 5 + 8 = 103 reais. A diferença de 3 reais supera um centavo. O segundo recupera N04.2. Os testes usam um modelo simulado. Para as atividades adicionais no Windows, execute os comandos abaixo e escolha o ambiente .venv como kernel. No macOS ou Linux use python3 e substitua .venv\Scripts\python.exe por .venv/bin/python.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe avaliar.py
.venv\Scripts\python.exe -m unittest -v
```

## Ler imagens e comparar configurações

Instale separadamente o [Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html) com dados de inglês eng e adicione a pasta do executável ao caminho de comandos. As etiquetas sintéticas evitam acentos. Confira a imagem lado a lado com o terminal. Os resultados originais já estão em [leituras.json](saida/leituras.json).

```powershell
tesseract --list-langs
.venv\Scripts\python.exe motor.py base/teste/G052.png
.venv\Scripts\python.exe motor.py base/teste/G049.pdf
.venv\Scripts\python.exe leitura.py
```

O laudo mais recente substitui o anterior. A leitura em lote regrava leituras.json e imprime o resumo. ocr.txt preserva a medição da entrega. Os cinco arquivos de página digitalizada repetem imagens da mesma divisão. Não os conte como novas amostras. gerar_base.py recria e substitui a base. normas.py republica a edição e exige revisão do identificador em motor.py. Nenhum dos dois é necessário para estudar.

## Experimento opcional com geração local

Use Ollama em execução com um modelo instalado, por exemplo qwen3:4b se couber no seu computador. Substitua o nome pelo exibido em ollama list. A chamada é local e utiliza apenas pergunta e textos normativos. Use apenas dados fictícios.

```powershell
ollama list
python busca.py "Qual a tolerância em centavos?" --modelo qwen3:4b
python comparar_local.py qwen3:4b validacao
python comparar_local.py qwen3:4b teste
```

Se aparecer RESERVA, veja se o servidor e o modelo estão disponíveis. Um acerto da reserva pertence ao sistema completo. Não o atribua ao modelo. Neste pacote não há pesos de redes neurais. Veja [contrato e limites](doc/08.md).

## Organização

- [Normas e conteúdo estruturado](edicao.json) · quatro fontes, texto, identificadores e resumos.
- [Base rotulada](base/rotulos.jsonl) · uma linha por imagem, unidades do gabarito em centavos.
- [Perguntas](perguntas.txt) · uma linha por norma, 16 perguntas separadas por barra vertical.
- [Resultados reproduzíveis](saida/) · predições, métricas, leituras, laudo e testes.
- [Código de avaliação](avaliar.py) · treino de dois classificadores pequenos, comparação com três buscas e teste do motor.
