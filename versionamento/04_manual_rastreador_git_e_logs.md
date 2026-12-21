# 04 · Manual Técnico — Rastreador Python de Branches, Trabalho em Andamento e Logs

## Enunciado da Etapa (Ferramenta Transversal de Observabilidade Git)

Quando um projeto cresce em módulos alternados entre duas contas (`luizoryone@gmail.com` local e `emirados2000@hotmail.com` no **Microsoft Edge** com **VS Code Online**), é fácil perder a visão de: (1) **em qual branch estou agora**, (2) **o que está sendo feito e ainda não foi integrado à `main`** e (3) **qual é o log histórico do que já foi entregue por cada colaborador**. Para resolver isso de forma automatizada, foi criado o script [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py) acompanhado de sua suíte de testes [test_rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/test_rastreador_git.py).

> **Referências Cruzadas:** este script atende diretamente à necessidade de auditoria e continuidade de tarefas definida em [00_planejamento_cicd_e_incrementos.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/00_planejamento_cicd_e_incrementos.md). Ele funciona mesmo antes do `git init` de [01_manual_setup_git_github_e_dois_usuarios.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md) (exibindo orientação segura), é executado automaticamente na nuvem pelo Job 1 de [02_manual_github_actions_cicd.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md) e registra as entregas alternadas do Frontend descritas em [03_manual_frontend_v1_e_tarefas_alternadas.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md).

---

## Organograma de Funcionamento do `rastreador_git.py`

```mermaid
flowchart LR
    CLI["Comando: python rastreador_git.py"] --> CHK{"Pasta e um repositorio Git?"}
    CHK -->|Nao| MSG["Retorna aviso didatico sem erro fatal"]
    CHK -->|Sim| SUB["Executa subcomandos Git via subprocess (UTF-8)"]
    SUB --> B1["Branch ativa e lista de branches (git branch -a)"]
    SUB --> B2["Em andamento no disco (git status --porcelain)"]
    SUB --> B3["Commits exclusivos da branch (git log main..HEAD)"]
    SUB --> B4["Log historico geral (git log --all) + Mapa de E-mails"]
    B1 --> AGG["Estrutura consolidada em dicionario Python"]
    B2 --> AGG
    B3 --> AGG
    B4 --> AGG
    AGG --> TERM["Resumo legivel no Terminal"]
    AGG --> LOGS["Salva versionamento/logs/historico_branches.json e log_status_atual.md"]
```

---

## Explicação Detalhada do Código, Tecnologias e Comandos Git Usados Internamente

O script [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py) usa **zero dependências externas** — apenas módulos nativos da biblioteca padrão do **Python** (`subprocess`, `json`, `datetime`, `pathlib` e `argparse`), mantendo a mesma filosofia limpa de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py). Veja o papel de cada componente:

1. **`PAPEIS_COLABORADORES` e `identificar_papel(email)`:** dicionário que reconhece automaticamente `luizoryone@gmail.com` como *Usuário A · Mantenedor Local (VS Code Desktop)* e `emirados2000@hotmail.com` como *Usuário B · Colaborador Remoto (Edge / VS Code Online)*.
2. **`executar_git(args, raiz)`:** utiliza `subprocess.run` com `capture_output=True`, `text=True` e `encoding="utf-8"` para invocar o binário **Git** de forma segura sem usar shell intermediário (evitando injeção de comandos e problemas de acentuação no Windows).
3. **Subcomandos Git executados internamente por `coletar_estado_repositorio()`:**
   - `git rev-parse --is-inside-work-tree`: verifica de forma confiável se o diretório já foi inicializado com `git init`.
   - `git branch --show-current` e `git branch -a --format=%(refname:short)`: descobre a branch ativa e lista todas as branches locais e remotas (`origin/...`).
   - `git remote -v`: lista os endereços remotos configurados.
   - `git status --porcelain=v1`: saída estável voltada para programas (*plumbing/porcelain*), onde os dois primeiros caracteres de cada linha distinguem exatamente:
     - `??`: arquivos novos ainda não rastreados (*untracked*);
     - 1ª coluna preenchida: alterações na **Staging Area** (prontas para `git commit`);
     - 2ª coluna preenchida: alterações modificadas no diretório de trabalho ainda não adicionadas com `git add`.
   - `git log main..HEAD`: comando-chave para saber **o que está sendo feito exclusivamente nesta branch**! Ele lista somente os commits alcançáveis a partir do ponteiro atual (`HEAD`) que ainda **não** existem na branch `main`.
   - `git log --all -n <limite> --pretty=format:...`: extrai o **log histórico do que já foi feito** em todas as branches, usando o caractere invisível de controle ASCII `0x1F` (*Unit Separator*) como separador de campos — muito mais seguro do que vírgula ou `|`, pois nunca colide com caracteres digitados nas mensagens de commit!
4. **`salvar_logs(dados, raiz)`:** cria automaticamente a pasta `versionamento/logs/` e grava dois arquivos complementares:
   - `versionamento/logs/historico_branches.json`: dados estruturados em **JSON** (*JavaScript Object Notation*) com codificação **UTF-8** (*Unicode Transformation Format 8-bit*), ideais para consumo por scripts ou painéis futuros.
   - `versionamento/logs/log_status_atual.md`: relatório formatado em **Markdown** (`.md`) pronto para leitura visual com `Ctrl+Shift+V` no **VS Code** (*Visual Studio Code*), contendo tabelas de colaboração por e-mail e histórico de commits.

---

## Comandos de Uso no Terminal (PowerShell / Bash)

```powershell
# Uso padrao: exibe resumo no terminal e salva os dois arquivos em versionamento/logs/
python rastreador_git.py

# Consultar os ultimos 50 commits do historico
python rastreador_git.py --limite 50

# Apenas visualizar no terminal sem gravar arquivos em disco (modo usado no GitHub Actions CI)
python rastreador_git.py --sem-salvar

# Inspecionar um repositorio Git em outra pasta do computador
python rastreador_git.py --caminho "F:\OutroProjeto" --sem-salvar

# Rodar apenas os testes automatizados do rastreador (sem alterar seu repositorio real!)
python -m unittest test_rastreador_git.py -v
```

---

## Como Funcionam os Testes em `test_rastreador_git.py`

O arquivo [test_rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/test_rastreador_git.py) usa o framework nativo `unittest` e o módulo `tempfile.TemporaryDirectory` do **Python** para provar o funcionamento real do rastreador em **dois cenários completos e isolados**, sem nunca sujar a pasta `F:\CURSOEMCURSO\GasLab`:

1. **`test_identificar_papeis_equipe`:** confirma o mapeamento exato dos dois e-mails (`luizoryone@gmail.com` e `emirados2000@hotmail.com`) e o fallback para terceiros.
2. **`test_diretorio_sem_git_nao_falha`:** confirma que rodar em uma pasta ainda sem `.git` não gera exceção nem quebra o programa.
3. **`test_rastreamento_completo_duas_contas_e_feature_branch`:** cria um repositório **Git** real temporário do zero, faz um commit na `main` assinado por `luizoryone@gmail.com`, cria a branch `feat/frontend-consumo-zero`, faz um commit assinado por `emirados2000@hotmail.com`, deixa um arquivo em andamento sem commit (`rascunho_em_progresso.txt`), executa `coletar_estado_repositorio()` e `salvar_logs()`, e comprova que o rastreador separa perfeitamente o trabalho em andamento, o commit exclusivo da branch e o placar de `1` commit para cada colaborador!

---

## Perguntas e Respostas para Esgotar o Entendimento

**1. O que significa a notação `main..HEAD` no comando `git log main..HEAD`?**
`HEAD` é o ponteiro especial do **Git** que indica exatamente onde você está agora (o último commit da branch ativa). A notação de intervalo `A..B` significa *"mostre todos os commits presentes em `B` que ainda não estão em `A`"*. Portanto, `main..HEAD` isola com precisão cirúrgica o trabalho novo da sua branch atual que ainda falta integrar na `main`.

**2. Por que usar `git status --porcelain=v1` em vez de apenas `git status` dentro de um script Python?**
A saída normal de `git status` foi feita para leitura humana: muda conforme o idioma configurado no sistema operacional (português, inglês) e pode mudar de layout entre versões do **Git**. Já a opção `--porcelain=v1` tem contrato de estabilidade garantido pelos criadores do **Git**, devolvendo sempre códigos de duas letras fixos e previsíveis para programas automatizados.

**3. Por que o workflow do GitHub Actions chama `python rastreador_git.py --sem-salvar` em vez de `python rastreador_git.py`?**
Porque no ambiente de **CI** (*Continuous Integration* — Integração Contínua), o Job 1 roda em uma máquina virtual temporária com permissão somente-leitura (`contents: read`) apenas para **validar** que o script funciona sobre o histórico do repositório. Gravar arquivos na nuvem sem enviá-los de volta seria descartado ao fim da execução; já na sua máquina local, rodar sem `--sem-salvar` atualiza `versionamento/logs/` para sua consulta e documentação contínua.

**4. O que devo fazer se quiser que os logs de `versionamento/logs/` também fiquem salvos no GitHub?**
Como `.gitignore` ignora apenas arquivos soltos `*.log` e **não** ignora `versionamento/logs/historico_branches.json` nem `versionamento/logs/log_status_atual.md`, basta rodar `python rastreador_git.py` depois de cada *merge* na `main` e, quando quiser registrar um marco de entrega (*checkpoint*), fazer um commit de documentação (`docs(logs): atualiza rastreamento apos modulo X`).

**5. Como este rastreador se conecta às próximas etapas do projeto (Módulos 4, 5 e 6)?**
À medida que você avançar para o **Módulo 4** (consulta de normas no Frontend), **Módulo 5** (conflito controlado de merge) e **Módulo 6** (**CD** — *Continuous Deployment* com **GitHub Pages**), rodar `python rastreador_git.py` após cada tarefa mostrará o crescimento real da tabela de colaboração entre `luizoryone@gmail.com` e `emirados2000@hotmail.com`, servindo como diário de bordo auditável de todo o seu aprendizado de **Git** e **CI/CD**.
