# 02 · Manual Técnico — Pipeline GitHub Actions (CI/CD) e Proteção de Branch

## Enunciado da Etapa (Módulo 1)

Ter dois colaboradores enviando código sem verificação automática transforma rapidamente a branch principal `main` em fonte de bugs. Este manual explica em detalhes o arquivo [.github/workflows/ci-gaslab.yml](file:///F:/CURSOEMCURSO/GasLab/.github/workflows/ci-gaslab.yml) e o modelo [.github/PULL_REQUEST_TEMPLATE.md](file:///F:/CURSOEMCURSO/GasLab/.github/PULL_REQUEST_TEMPLATE.md), mostrando como o **GitHub Actions** executa **CI** (*Continuous Integration* — Integração Contínua) automaticamente na nuvem a cada alteração de `luizoryone@gmail.com` ou `emirados2000@hotmail.com`.

> **Referências Cruzadas:** este manual detalha o **Módulo 1** de [00_planejamento_cicd_e_incrementos.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/00_planejamento_cicd_e_incrementos.md). Ele só começa a rodar na nuvem depois que você conclui o `git push` de [01_manual_setup_git_github_e_dois_usuarios.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md), valida automaticamente os códigos criados na Fase 1 (`motor.py`, `busca.py`, `test_lab.py`), o Frontend de [03_manual_frontend_v1_e_tarefas_alternadas.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) e o rastreador de [04_manual_rastreador_git_e_logs.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md).

---

## Organograma Interno do Workflow `ci-gaslab.yml`

```mermaid
flowchart LR
    EV["Evento: Push em main/feat/fix/docs OU Pull Request para main OU Execucao Manual"] --> J1["Job 1: backend-python-ci (Runner Ubuntu + Python 3.12)"]
    EV --> J2["Job 2: frontend-qualidade-ci (Runner Ubuntu + Node.js 20)"]

    J1 --> S1["unittest -v + motor.py + laudo.json + busca.py + rastreador_git.py"]
    J2 --> S2["Verifica HTML/CSS/JS + node --check + 3 testes da regra tarifaria JS"]

    S1 --> J3["Job 3: governanca-pr-e-documentacao (needs: Job 1 e Job 2)"]
    S2 --> J3
    J3 --> S3["Confere manuais em versionamento/ + Publica GitHub Step Summary"]
```

---

## Anatomia Completa do Arquivo `.github/workflows/ci-gaslab.yml`

O **GitHub Actions** lê arquivos escritos em **YAML** (*YAML Ain't Markup Language* — linguagem de serialização legível baseada em indentação por espaços) colocados obrigatoriamente na pasta `.github/workflows/`. Cada bloco do nosso workflow tem uma função precisa:

1. **Cabeçalho e Gatilhos (`name` e `on`):**
   - `push` em `main`, `feat/**`, `fix/**` e `docs/**`: sempre que qualquer um dos dois usuários enviar um commit em uma branch dessas famílias, o **CI** (*Continuous Integration*) roda imediatamente.
   - `pull_request` direcionado à `main`: sempre que um **PR** (*Pull Request* — Solicitação de Integração) é aberto ou recebe novo commit, o GitHub cria um *merge* simulado temporário e valida se a junção continua íntegra.
   - `workflow_dispatch`: habilita um botão **Run workflow** na aba **Actions** do GitHub para disparo manual a qualquer momento.
2. **Princípio do Menor Privilégio (`permissions: contents: read`):**
   - Concede ao *token* temporário do workflow apenas permissão de **leitura** do repositório. É uma boa prática essencial de **DevSecOps** (*Development, Security and Operations* — Desenvolvimento, Segurança e Operações) para impedir que scripts do pipeline modifiquem o repositório sem necessidade.
3. **Execução Paralela vs. Sequencial (`jobs` e `needs`):**
   - **`backend-python-ci`** e **`frontend-qualidade-ci`** não têm `needs`, portanto rodam **em paralelo** em duas máquinas virtuais **Linux** (*runners* `ubuntu-latest`) independentes, reduzindo o tempo total de feedback!
   - **`governanca-pr-e-documentacao`** declara `needs: [backend-python-ci, frontend-qualidade-ci]`, formando um **DAG** (*Directed Acyclic Graph* — Grafo Acíclico Dirigido): ele só inicia se os dois jobs técnicos anteriores passarem com código de saída `0` (sucesso).
4. **Steps do Job 1 (`backend-python-ci`):**
   - `actions/checkout@v4` com `fetch-depth: 0`: baixa o repositório com o **histórico completo de commits e branches** (sem `fetch-depth: 0`, o clone padrão seria raso com apenas 1 commit, impedindo o `rastreador_git.py` de inspecionar o histórico!).
   - `actions/setup-python@v5` (`python-version: "3.12"`): provisiona exatamente o interpretador **Python 3.12** recomendado no `README.md`.
   - `python -m unittest -v`: executa **todos** os testes automatizados — os 12 testes da Fase 1 ([test_lab.py](file:///F:/CURSOEMCURSO/GasLab/test_lab.py)) e os 3 testes do rastreador ([test_rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/test_rastreador_git.py)).
   - Execução de `motor.py` + asserção em [saida/laudo.json](file:///F:/CURSOEMCURSO/GasLab/saida/laudo.json): garante ponta a ponta que a conta de Celina continua produzindo `esperado == 10300` e `status == 'DIVERGE'`.
   - Execução de `busca.py` e `rastreador_git.py --sem-salvar --limite 10`: garante que a **CLI** (*Command-Line Interface*) de busca e o rastreador não quebrem.
5. **Steps do Job 2 (`frontend-qualidade-ci`):**
   - `actions/setup-node@v4` (`node-version: "20"`): disponibiliza o motor **Node.js** para validar **JS** (*JavaScript*) no terminal sem abrir navegador.
   - Checagem estrutural dos três arquivos (`frontend/index.html`, `frontend/styles.css`, `frontend/app.js`) garantindo que o **HTML** (*HyperText Markup Language*) referencia corretamente o **CSS** (*Cascading Style Sheets*) e o **JS**.
   - `node --check frontend/app.js`: valida a sintaxe do **JavaScript** (qualquer chave esquecida ou erro de digitação do Usuário B no VS Code Online quebra o pipeline imediatamente!).
   - **Testes unitários de paridade tarifária em JS:** executa `auditarFatura()` diretamente no Node.js sobre três cenários críticos — **Celina** (`25 m³` $\rightarrow$ `10300`, `DIVERGE`), **G052** (`10 m³` $\rightarrow$ `3800`, `CONFERE`) e **Tolerância de 1 centavo** (`0 m³`, `R$ 8,01` $\rightarrow$ `800`, `delta=1`, `CONFERE`). Assim o **CI** garante que Frontend e Backend nunca divirjam nas regras `N01`–`N04`!
6. **Steps do Job 3 (`governanca-pr-e-documentacao`):**
   - Confere que os manuais essenciais em `versionamento/` não foram apagados acidentalmente.
   - Escreve na variável especial `$GITHUB_STEP_SUMMARY`, que renderiza um cartão visual formatado em **Markdown** direto na página de resumo da execução na aba **Actions** do GitHub!

---

## Como Ativar a Proteção da Branch `main` no GitHub (Passo a Passo)

Para transformar o **GitHub Actions** em uma **barreira real de qualidade** (e não apenas um aviso decorativo), configure como `luizoryone@gmail.com` no GitHub Web:

1. Acesse **Settings** (Configurações) $\rightarrow$ **Branches** (ou **Rules $\rightarrow$ Rulesets**).
2. Clique em **Add branch protection rule** (Adicionar regra de proteção) e digite `main` em **Branch name pattern**.
3. Marque as seguintes proteções essenciais de trabalho em equipe:
   - **Require a pull request before merging** (Exigir **PR** antes do *merge*) — e marque **Require approvals (1)** para que o outro colaborador revise antes de integrar (nota: se testar sozinho em momentos rápidos, você pode deixar 0 aprovações obrigatórias e manter a revisão como disciplina, ou manter 1 aprovação usando sempre as duas contas alternadas!).
   - **Require status checks to pass before merging** (Exigir aprovação dos checks de **CI**) — pesquise e selecione os três nomes exatos dos jobs após a primeira execução:
     - `Backend Python (Motor, Busca, Rastreador e Testes)`
     - `Frontend MVP (HTML, CSS e JavaScript)`
     - `Governanca de Documentacao e Resumo CI`
   - **Require branches to be up to date before merging** (Exigir que a branch esteja atualizada com a `main` antes do *merge*).
4. Salve as alterações. A partir desse instante, **nenhum código quebrado entra na `main`**, mesmo que alguém tente!

---

## Papel do `.github/PULL_REQUEST_TEMPLATE.md`

Sempre que `luizoryone@gmail.com` ou `emirados2000@hotmail.com` abrir um **PR** (*Pull Request*), o GitHub preencherá automaticamente a descrição com o checklist salvo em [.github/PULL_REQUEST_TEMPLATE.md](file:///F:/CURSOEMCURSO/GasLab/.github/PULL_REQUEST_TEMPLATE.md), padronizando a comunicação da equipe: qual tarefa está sendo entregue, quem é o responsável, de qual branch para qual branch vai o código e se os testes e manuais foram atualizados.

---

## Perguntas e Respostas para Esgotar o Entendimento

**1. O que é um "Runner" no GitHub Actions?**
É uma máquina virtual limpa (no nosso caso, `ubuntu-latest` — um servidor **Linux** Ubuntu recém-criado) provisionada sob demanda pela nuvem do GitHub para executar cada `job`. Ao terminar o job, essa máquina virtual é destruída automaticamente. Por isso cada job começa sempre com `actions/checkout@v4` para baixar o código.

**2. Por que usamos `fetch-depth: 0` no Job 1 e não nos Jobs 2 e 3?**
Por padrão, `actions/checkout@v4` faz um clone raso (`fetch-depth: 1`), baixando apenas o último commit para ser mais rápido. Nos Jobs 2 e 3 isso basta, pois só inspecionamos arquivos atuais. Já no Job 1 executamos [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py), que lê o histórico de commits e branches — logo `fetch-depth: 0` traz todo o grafo do **Git**.

**3. Por que o Job 2 consegue testar `frontend/app.js` no Node.js sem abrir um navegador como Chrome ou Edge?**
Porque escrevemos a lógica de negócio (`validarFatos`, `auditarFatura`, `formatarReais`) como **funções puras** desacopladas do **DOM** (*Document Object Model* — árvore de elementos visuais da página HTML), e protegemos o código de interface com `if (typeof document !== "undefined")`. Essa separação arquitetural permite executar testes unitários ultrarrápidos no **Node.js** dentro do **CI**!

**4. O que acontece se o Usuário B cometer um erro de sintaxe em `frontend/app.js` no VS Code Online e abrir um Pull Request?**
O Job 1 (`backend-python-ci`) ficará **verde**, o Job 2 (`frontend-qualidade-ci`) ficará **vermelho** exatamente no passo `node --check frontend/app.js` indicando o número da linha com erro, o Job 3 será **pulado** (*skipped*) por depender do Job 2, e o botão **Merge pull request** ficará bloqueado pela regra de proteção da `main`. Bastará ao Usuário B corrigir a linha na mesma branch e fazer novo commit para o **CI** reexecutar automaticamente e ficar tudo verde.

**5. Qual a diferença entre o trigger `push` e o trigger `pull_request` no mesmo workflow?**
`push` valida sua branch enquanto você ainda está trabalhando nela (feedback rápido antes mesmo de chamar o colega). `pull_request` valida o **resultado exato da fusão simulada** entre a sua branch e o estado mais recente da `main` — detectando problemas que só apareceriam quando duas alterações diferentes se juntam!
