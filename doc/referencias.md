# Glossário cruzado e leituras

[Mapa](00.md) · [Medições](resultados.md)

| Termo | Significado e aplicação | Onde testar |
|---|---|---|
| Fato | Dado declarado e conferido, por exemplo leitura 145 | [Contrato](03.md) |
| Regra | Condição e ação aplicáveis a fatos válidos | [Faixas](05.md) |
| OCR (Optical Character Recognition) | Reconhecimento óptico de caracteres, que produz texto bruto | [Entrada](02.md) |
| PDF (Portable Document Format) | Documento portátil com texto ou imagem digitalizada | [Normas](../normas/) |
| JSON (JavaScript Object Notation) | Representação textual de campos e valores | [Laudo](../saida/laudo.json) |
| JSONL (JavaScript Object Notation Lines) | Um registro estruturado por linha | [Rótulos](../base/rotulos.jsonl) |
| SHA-256 (Secure Hash Algorithm de 256 bits) | Resumo criptográfico de bytes | [Integridade](04.md) |
| Vetor | Sequência ordenada de números que representa um texto | [Similaridade](06.md) |
| RAG (Retrieval-Augmented Generation) | Geração aumentada por recuperação de evidências | [Busca](07.md) |
| LLM (Large Language Model) | Grande modelo de linguagem que propõe a seleção | [Limites](08.md) |
| Reserva extrativa | Cópia literal após falha do analista | [Orquestração](09.md) |
| Abstenção | Interrupção explícita quando faltam condições | [Seleção](08.md) |
| F1 | Média harmônica entre precisão e revocação | [Avaliação](10.md) |
| Vazamento | Informação do teste influenciando desenvolvimento | [Limitações](resultados.md) |

## Referências técnicas para aprofundar

- [Tesseract · qualidade e modos de segmentação](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) para investigar linhas e blocos.
- [Python · classes de dados](https://docs.python.org/3/library/dataclasses.html) para estudar frozen e seus limites.
- [Python · funções de resumo](https://docs.python.org/3/library/hashlib.html) para comparar digest e hexdigest.
- [scikit-learn · extração de características](https://scikit-learn.org/stable/modules/feature_extraction.html) para entender contagens, pesos e colisões.
- [Ollama · geração](https://docs.ollama.com/api/generate) e [saídas estruturadas](https://docs.ollama.com/capabilities/structured-outputs) para inspecionar o contrato.
- [statsmodels · McNemar](https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html) para comparar o teste exato com a implementação didática.

A inspiração de arquitetura veio do relatório Fatura Aberta fornecido pelo estudante. As quatro normas e os valores foram escritos para este laboratório.
