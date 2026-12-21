# 00 · Planejamento Mestre da Fase 2 — Versionamento em Equipe, CI/CD e Incrementos Alternados

## Enunciado Geral da Fase 2

O objetivo central da **Fase 2 do GasLab** é dominar, na prática real, a engenharia de **Versionamento Colaborativo**, **CI/CD** (*Continuous Integration / Continuous Delivery e Continuous Deployment* — Integração Contínua e Entrega/Implantação Contínua) com **GitHub Actions**, e a **gestão de projetos em grupo** simulando dois desenvolvedores reais trabalhando em paralelo e em alternância sobre o mesmo repositório:

- **Usuário A (Mantenedor Local):** conta `luizoryone@gmail.com`, operando no computador Windows na pasta `F:\CURSOEMCURSO\GasLab` com o **VS Code** (*Visual Studio Code* — **IDE**, *Integrated Development Environment* / Ambiente de Desenvolvimento Integrado) e **CLI** (*Command-Line Interface* — Interface de Linha de Comando) via PowerShell.
- **Usuário B (Colaborador Remoto):** conta `emirados2000@hotmail.com`, operando isoladamente no navegador **Microsoft Edge** com o **VS Code Online** (`github.dev` ou **GitHub Codespaces** — editor completo em nuvem direto no navegador) para fazer incrementos pontuais em **branches** (ramificações isoladas de código), abrir **PRs** (*Pull Requests* — Solicitações de Integração) e validar tudo no **CI** (*Continuous Integration* — Integração Contínua).

> **Nota Didática sobre Referências Cruzadas:** este documento é o mapa-mestre da Fase 2. Ele se conecta diretamente à **Fase 1** ([motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py), [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py), [test_lab.py](file:///F:/CURSOEMCURSO/GasLab/test_lab.py) e [edicao.json](file:///F:/CURSOEMCURSO/GasLab/edicao.json)), pois todas as regras determinísticas `N01`–`N04` criadas lá agora ganham proteção automática de **CI/CD** (*Continuous Integration / Continuous Delivery*) e interface visual de **Frontend** (*camada visual executada no navegador do usuário*). A partir daqui, avance na sequência: [Manual 01](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md) $\rightarrow$ [Manual 02](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md) $\rightarrow$ [Manual 03](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) $\rightarrow$ [Manual 04](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md).

---

## Organograma do Fluxo Colaborativo com Dois Usuários e GitHub Actions

```mermaid
flowchart TD
    M0["Branch main protegida no GitHub (Codigo estavel e validado)"]

    M0 --> UA["Usuario A (luizoryone@gmail.com) no VS Code Desktop Local"]
    M0 --> UB["Usuario B (emirados2000@hotmail.com) no Microsoft Edge + VS Code Online"]

    UA --> BA["Cria branch feat/modulo-X-local -> Edita -> Commit -> Push"]
    UB --> BB["Cria branch feat/modulo-Y-online -> Edita no Browser -> Commit -> Push"]

    BA --> PR["Abre PR (Pull Request - Solicitacao de Integracao) para main"]
    BB --> PR

    PR --> GHA["GitHub Actions dispara Pipeline CI/CD Automaticamente"]
    GHA --> J1["Job 1: Backend Python (unittest + motor.py + busca.py + rastreador_git.py)"]
    GHA --> J2["Job 2: Frontend MVP (HTML/CSS/JS + node --check + testes JS)"]
    J1 --> J3["Job 3: Governanca de Documentacao (versionamento/ + Step Summary)"]
    J2 --> J3

    J3 --> GATE{"Todos os Jobs Verdes + Revisao do Outro Usuario?"}
    GATE -->|Nao| FIX["Corrige na mesma branch e faz novo Commit/Push"]
    FIX --> GHA
    GATE -->|Sim| MERGE["Merge na main + Atualiza local (git pull) + Roda rastreador_git.py"]
    MERGE --> M0
```

---

## Planejamento Completo dos Incrementos Alternados (Como, Quando, Onde e Por Quê)

A estratégia pedagógica consiste em **incrementos pequenos, atômicos e alternados** (*small batches* — lotes pequenos, conceito central de **DevOps**, *Development and Operations* / Desenvolvimento e Operações). Cada tarefa toca poucos arquivos, evita conflitos gigantes no início e, mais adiante, introduz **conflitos controlados de merge** para que você aprenda a resolvê-los com total segurança.

| Módulo / Tarefa | Responsável (Conta) | Onde Executa | Nome da Branch Sugerida | O Que Será Feito (Escopo Pequeno) | Por Quê e Convergência com Outras Tarefas | Manual de Referência |
|---|---|---|---|---|---|---|
| **Módulo 0 — Fundação Local** | Usuário A (`luizoryone@gmail.com`) | VS Code Desktop (Windows) | `main` (commit inicial) | Inicializar **Git** (*VCS* — *Version Control System* / Sistema de Controle de Versão), validar `.gitignore`, subir código da Fase 1 + Frontend **MVP** (*Minimum Viable Product* — Produto Mínimo Viável) v1 + **GitHub Actions** + `rastreador_git.py` para o GitHub e convidar `emirados2000@hotmail.com`. | Cria a âncora única de verdade na nuvem. **Necessário antes** de qualquer ação do Usuário B no navegador. | [Manual 01](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md) |
| **Módulo 1 — Proteção e Primeiro CI Verde** | Usuário A (`luizoryone@gmail.com`) | GitHub Web (Chrome/Firefox) | Configuração da `main` | Ativar *Branch Protection Rules* (Regras de Proteção de Branch) na `main` exigindo **PR** (*Pull Request*) e aprovação dos 3 jobs de `.github/workflows/ci-gaslab.yml`. | Impede commits acidentais direto na `main` e obriga todo incremento a provar qualidade no **CI** (*Continuous Integration*). **Converge com** o Módulo 2. | [Manual 02](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md) |
| **Módulo 2 — Primeira Alteração Pontual no VS Code Online (Tarefa 3B)** | Usuário B (`emirados2000@hotmail.com`) | Microsoft Edge + `github.dev` (VS Code Online) | `feat/frontend-preset-consumo-zero` | Adicionar no Frontend v1 o botão **"Carregar Consumo Zero (0 m³)"** (`anterior=50, atual=50, consumo=0, cobrado=8.00 -> CONFERE`) em `frontend/index.html` e `frontend/app.js`, abrir **PR** usando o template e aguardar o **CI** ficar verde. | Primeiro ciclo real ponta a ponta do Usuário B sem instalar nada no PC. **Depende** do Módulo 0 e **prepara** a revisão pelo Usuário A. | [Manual 03](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) |
| **Módulo 3 — Revisão de PR, Merge e Rastreamento Local (Tarefa 3A)** | Usuário A (`luizoryone@gmail.com`) | GitHub Web + VS Code Desktop | `main` (via *merge*) + `feat/frontend-tema-alto-contraste` | Revisar e aprovar o **PR** do Usuário B, executar `git pull origin main` localmente, rodar `python rastreador_git.py` para registrar ambos os e-mails no log e, em seguida, criar a branch `feat/frontend-tema-alto-contraste` adicionando um alternador visual (tema claro/escuro) no **CSS** (*Cascading Style Sheets* — Folhas de Estilo em Cascata). | Ensina sincronização (`git pull`), auditoria de histórico com dois autores e início do próximo incremento alternado. **Conecta** o trabalho do Usuário B ao rastreador do [Manual 04](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md). | [Manual 03](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) e [Manual 04](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md) |
| **Módulo 4 — Consulta de Normas no Frontend + Simulação de Falha no CI** | Usuário B (`emirados2000@hotmail.com`) | Microsoft Edge + VS Code Online | `feat/frontend-consulta-normas` | Adicionar um bloco simples de busca rápida das 4 normas `N01`–`N04` no Frontend **e** provocar propositalmente 1 erro de sintaxe ou regra em um commit de teste para ver o **GitHub Actions** bloquear o **PR** em vermelho, depois corrigir no commit seguinte para ver ficar verde. | Dominar o ciclo real *vermelho $\rightarrow$ diagnóstico nos logs do CI $\rightarrow$ correção $\rightarrow$ verde*. **Converge** com os conceitos de busca da Fase 1 ([busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py)). | Próximo Manual `05` (a criar na execução do Módulo 4) |
| **Módulo 5 — Conflito Controlado de Merge (*Merge Conflict*)** | Usuário A e Usuário B (simultâneos) | VS Code Desktop e Edge Online | `feat/badge-versao-a` e `feat/badge-versao-b` | Ambos alteram a mesma linha do `badge-versao` em `frontend/index.html` em branches separadas; o primeiro integra na `main`, o segundo enfrenta conflito real de *merge*, resolve conscientemente mantendo o melhor dos dois lados e valida no **CI**. | Perder definitivamente o medo de conflitos de **Git**, habilidade indispensável em equipes reais. | Próximo Manual `06` (a criar na execução do Módulo 5) |
| **Módulo 6 — CD (*Continuous Deployment*) com GitHub Pages e Releases com Tags** | Usuário A (`luizoryone@gmail.com`) + Revisão do Usuário B | VS Code Desktop + GitHub Actions | `feat/cd-github-pages` + Tag `v1.0.0` | Estender o workflow **YAML** (*YAML Ain't Markup Language*) para publicar automaticamente a pasta `frontend/` no **GitHub Pages** sempre que houver *merge* aprovado na `main`, e criar uma **Tag Semântica** (`v1.0.0` — *Semantic Versioning* / Versionamento Semântico). | Fecha o ciclo completo **CI + CD**: da alteração de um colaborador no navegador à publicação automática em **URL** (*Uniform Resource Locator*) pública ao vivo! | Próximo Manual `07` (a criar na execução do Módulo 6) |

---

## Como Funciona a Governança de Documentação Contínua na Pasta `versionamento/`

Para que cada incremento gere aprendizado sólido e histórico auditável, o projeto adota a regra de **Documentação Viva por Etapa**:
1. Toda nova tarefa entregue ganha uma entrada documentada em `versionamento/` numerada sequencialmente (`00`, `01`, `02`, `03`, `04`, `05`...).
2. Cada manual explica **todos** os códigos, comandos, tecnologias, siglas (sempre por extenso) e inclui referências cruzadas com o que veio antes e com o que virá depois.
3. A pasta `versionamento/logs/` armazena automaticamente as fotografias geradas por [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py) em **JSON** (*JavaScript Object Notation*) e **Markdown** (`.md`), provando quem alterou qual branch e quando.
4. O próprio **GitHub Actions** (Job 3 em `.github/workflows/ci-gaslab.yml`) verifica se os manuais obrigatórios existem, integrando documentação como critério real de qualidade de engenharia (*Docs-as-Code* — Documentação como Código).

---

## Perguntas e Respostas para Esgotar o Entendimento do Planejamento

**1. O que significa exatamente CI/CD e qual a diferença entre CI, Entrega Contínua e Implantação Contínua?**
**CI** (*Continuous Integration* — Integração Contínua) é a prática de integrar código com frequência na branch principal disparando automaticamente testes e checagens (como nosso `unittest` e `node --check`) a cada *push* ou **PR** (*Pull Request*). **CD** pode significar duas coisas complementares: *Continuous Delivery* (Entrega Contínua — o software fica sempre testado e pronto para publicar com um clique humano) e *Continuous Deployment* (Implantação Contínua — após o **CI** aprovar, o sistema publica automaticamente em produção, como faremos no Módulo 6 com **GitHub Pages**).

**2. Por que começar a Fase 2 criando um Frontend simples em HTML, CSS e JavaScript puro em vez de usar frameworks pesados como React ou Next.js?**
Porque o foco central desta fase é dominar **Git, branches, Pull Requests, GitHub Actions e colaboração em dois navegadores**, e não lutar contra configurações complexas de empacotadores (*bundlers*). Com **HTML** (*HyperText Markup Language*), **CSS** (*Cascading Style Sheets*) e **JS** (*JavaScript*) puros, o Usuário B (`emirados2000@hotmail.com`) consegue abrir o **VS Code Online** (`github.dev`) no **Microsoft Edge**, editar em segundos sem precisar de terminal pesado, e o **GitHub Actions** valida a sintaxe e as regras de negócio em menos de 15 segundos.

**3. Por que usar dois e-mails diferentes (`luizoryone@gmail.com` e `emirados2000@hotmail.com`) em dois ambientes diferentes (VS Code Desktop vs. Microsoft Edge Online)?**
Porque em equipes reais ninguém trabalha no mesmo computador nem compartilha sessão. Separar a conta de **Mantenedor** no **VS Code Desktop** da conta de **Colaborador** no navegador **Microsoft Edge** (onde os *cookies* e a sessão do GitHub ficam 100% isolados do seu navegador principal) reproduz fielmente o ambiente corporativo: você verá dois avatares distintos nos commits, precisará de aprovação cruzada nos **PRs** (*Pull Requests*) e conseguirá testar o [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py) separando exatamente as contribuições de cada pessoa.

**4. Quando devo criar uma branch nova e quando posso commitar direto na `main`?**
Apenas no **commit inicial do Módulo 0** (para criar o repositório) fazemos commit direto na `main`. Depois de ativar a proteção de branch no Módulo 1, **nunca mais** se commita direto na `main`: toda alteração — mesmo uma linha de texto — nasce em uma branch nomeada por propósito (`feat/...` para funcionalidade nova, `fix/...` para correção de erro, `docs/...` para documentação) e só entra na `main` por meio de um **PR** (*Pull Request*) aprovado pelo **GitHub Actions**.

**5. Como os incrementos desta Fase 2 se conectam aos arquivos da Fase 1 (motor, busca, testes e normas)?**
Eles não substituem a Fase 1 — eles a **envolvem e elevam para engenharia de produção**. Os 12 testes originais de [test_lab.py](file:///F:/CURSOEMCURSO/GasLab/test_lab.py) e a validação de integridade **SHA-256** (*Secure Hash Algorithm* de 256 bits) de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py) passam a rodar automaticamente na nuvem em toda mudança; o Frontend espelha exatamente as normas `N01`–`N04` em centavos inteiros; e as próximas iterações do Frontend (Módulo 4) trarão para a tela a consulta de normas aprendida em [busca.py](file:///F:/CURSOEMCURSO/GasLab/busca.py).
