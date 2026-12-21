# 01 · Manual Técnico — Setup do Git, Publicação no GitHub e Colaboração com Dois Usuários

## Enunciado da Etapa (Módulo 0)

Antes de qualquer automação de **CI/CD** (*Continuous Integration / Continuous Delivery* — Integração e Entrega Contínua) rodar na nuvem, a pasta local `F:\CURSOEMCURSO\GasLab` precisa deixar de ser um diretório comum do Windows e tornar-se um repositório **Git** (*VCS* — *Version Control System* / Sistema de Controle de Versão) sincronizado com o **GitHub**, protegido por um arquivo `.gitignore` limpo e compartilhado formalmente entre as duas contas: **Usuário A** (`luizoryone@gmail.com`, local) e **Usuário B** (`emirados2000@hotmail.com`, remoto no **Microsoft Edge** com **VS Code Online**).

> **Referências Cruzadas:** este manual executa o **Módulo 0** definido em [00_planejamento_cicd_e_incrementos.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/00_planejamento_cicd_e_incrementos.md). Assim que você concluir o `git push` ao final deste guia, o **GitHub Actions** descrito em [02_manual_github_actions_cicd.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md) disparará automaticamente pela primeira vez, habilitando as tarefas do Frontend em [03_manual_frontend_v1_e_tarefas_alternadas.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) e a coleta de histórico em [04_manual_rastreador_git_e_logs.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md).

---

## Tecnologias e Arquivos Envolvidos Nesta Etapa

- **Git** (instalado localmente na versão `2.55.0`): sistema distribuído de controle de versão que registra fotografias (*commits*) do projeto com integridade criptográfica **SHA** (*Secure Hash Algorithm*).
- **GitHub**: plataforma em nuvem que hospeda o repositório remoto (*origin*), gerencia permissões de colaboradores, **PRs** (*Pull Requests* — Solicitações de Integração) e executa o **GitHub Actions**.
- **Arquivo `.gitignore`** ([.gitignore](file:///F:/CURSOEMCURSO/GasLab/.gitignore)): lista de padrões que instrui o **Git** a ignorar arquivos temporários e ambientes locais pesados (`.venv/`, `__pycache__/`, `.ipynb_checkpoints/`, arquivos de sistema como `Thumbs.db` e `.DS_Store`). *Por quê?* Porque dependências instaladas ocupam centenas de megabytes e variam entre Windows e Linux; no Git versiona-se apenas o manifesto `requirements.txt`, nunca a pasta `.venv/`.
- **Microsoft Edge + VS Code Online (`github.dev`)**: navegador dedicado exclusivamente à sessão da segunda conta (`emirados2000@hotmail.com`), permitindo abrir qualquer repositório do GitHub diretamente em um editor **VS Code** (*Visual Studio Code*) completo no navegador apenas trocando `.com` por `.dev` na **URL** (*Uniform Resource Locator* — Endereço Web) ou pressionando a tecla ponto (`.`) na página do repositório!

---

## Passo a Passo Comentado — Usuário A (`luizoryone@gmail.com`, Local no VS Code Desktop)

Abra o terminal **PowerShell** no **VS Code** (*Visual Studio Code*) dentro da pasta raiz `F:\CURSOEMCURSO\GasLab` e execute os blocos abaixo na ordem:

### Passo 1.1 — Conferir identidade Git local e inicializar o repositório

```powershell
# Verifica qual nome e e-mail assinarao seus commits locais
git config --global user.name
git config --global user.email

# Inicializa o repositorio Git criando a branch principal ja chamada 'main'
git init -b main

# Fixa explicitamente a identidade do Usuario A apenas neste repositorio (boas praticas)
git config --local user.name "luizoryone"
git config --local user.email "luizoryone@gmail.com"
```

**Explicação técnica:** `git init -b main` cria a pasta oculta `.git/` que guarda todo o banco de dados de versões, branches e histórico. O argumento `-b main` define o nome moderno padrão da branch principal (`main` em vez do antigo `master`). Usar `--local` garante que este repositório sempre assine commits com `luizoryone@gmail.com`, mesmo que você mude a configuração global no futuro.

### Passo 1.2 — Inspecionar o que o `.gitignore` filtrou e preparar o primeiro commit

```powershell
# Mostra quais arquivos serao rastreados (observe que .venv/ e __pycache__/ NAO aparecem!)
git status

# Adiciona todos os arquivos elegiveis a area de preparacao (Staging Area)
git add .

# Registra a primeira fotografia oficial (Commit) seguindo Conventional Commits
git commit -m "feat: inicia fase 2 com CI/CD GitHub Actions, frontend MVP v1 e rastreador Git"

# Confere o historico local recem-criado
git log --oneline -n 5
```

**Explicação técnica:** O **Git** opera em três áreas lógicas: (1) **Working Directory** (Diretório de Trabalho — arquivos editados no disco), (2) **Staging Area / Index** (Área de Preparação — onde `git add` seleciona exatamente o que entrará no próximo commit) e (3) **Repository** (Histórico permanente gravado por `git commit`). A mensagem usa o padrão **Conventional Commits** (`feat:`, `fix:`, `docs:`, `ci:`, `test:`), padrão de mercado que comunica instantaneamente a intenção da mudança.

### Passo 1.3 — Criar o repositório no GitHub e publicar a `main`

1. No seu navegador principal logado como `luizoryone@gmail.com`, acesse o **GitHub** e clique em **New repository** (Novo repositório).
2. Dê o nome `GasLab` (público ou privado — se quiser publicar o Frontend no **GitHub Pages** gratuitamente no Módulo 6, prefira **Public**), **NÃO** marque "Add a README", `.gitignore` nem licença (pois eles já existem localmente!), e clique em **Create repository**.
3. Copie a **URL** (*Uniform Resource Locator*) **HTTPS** (*HyperText Transfer Protocol Secure*) exibida (ex.: `https://github.com/SEU_USUARIO/GasLab.git`) e conecte no terminal local:

```powershell
# Conecta o repositorio local ao servidor remoto apelidado de 'origin'
git remote add origin https://github.com/SEU_USUARIO/GasLab.git

# Confere se o remoto foi registrado corretamente
git remote -v

# Envia a branch 'main' para a nuvem e vincula o rastreamento automatico (-u / --set-upstream)
git push -u origin main
```

**Explicação técnica:** `origin` é o apelido convencional do repositório remoto principal no GitHub. A flag `-u` (`--set-upstream`) vincula sua branch local `main` à branch remota `origin/main`, permitindo usar simplesmente `git pull` e `git push` nos comandos futuros. No Windows, o **GCM** (*Git Credential Manager* — Gerenciador de Credenciais do Git) abrirá uma janela de autenticação segura na primeira vez.

### Passo 1.4 — Convidar o Usuário B (`emirados2000@hotmail.com`) como Colaborador

1. Ainda logado como `luizoryone@gmail.com` na página do repositório `GasLab` no GitHub, abra **Settings** (Configurações) $\rightarrow$ **Collaborators** (Colaboradores) $\rightarrow$ **Add people** (Adicionar pessoas).
2. Digite o e-mail `emirados2000@hotmail.com` (ou o nome de usuário GitHub vinculado a essa conta) e envie o convite.
3. **Importante:** o convite precisa ser aceito pela segunda conta!

---

## Passo a Passo Comentado — Usuário B (`emirados2000@hotmail.com`, Microsoft Edge + VS Code Online)

1. Abra o navegador **Microsoft Edge**, onde a conta vinculada a `emirados2000@hotmail.com` já está logada no GitHub.
2. Aceite o convite de colaboração (via e-mail em `emirados2000@hotmail.com` ou diretamente nas notificações do GitHub no canto superior direito).
3. Acesse a página do repositório `https://github.com/SEU_USUARIO/GasLab`.
4. **Truque profissional para abrir o VS Code Online em 1 segundo:** com a página do repositório aberta no Microsoft Edge, pressione a tecla **`.`** (ponto final) no teclado — ou altere manualmente o domínio na barra de endereços de `github.com` para `github.dev` (`https://github.dev/SEU_USUARIO/GasLab`).
5. O navegador carregará o **VS Code Web** (*Visual Studio Code* na Web) autenticado como `emirados2000@hotmail.com`! Nele você poderá:
   - Criar branches clicando no nome da branch `main` no canto inferior esquerdo $\rightarrow$ **Create New Branch...**;
   - Editar arquivos como `frontend/index.html` e `frontend/app.js` diretamente;
   - Fazer *commit* e *push* pela aba **Source Control** (Controle do Código-Fonte, ícone de ramificação à esquerda, atalho `Ctrl+Shift+G`);
   - Abrir **PRs** (*Pull Requests*) diretamente pela interface do editor ou clicando no botão verde **Compare & pull request** no GitHub!

> **Observação sobre `github.dev` vs. GitHub Codespaces:** no `github.dev` (100% gratuito e instantâneo), você edita, commita, troca de branch e abre **PRs**, mas não há terminal **Linux** integrado — quem executa os testes Python e JavaScript para você é o **GitHub Actions** assim que o commit sobe! Se em algum módulo futuro você quiser também terminal interativo na nuvem no Microsoft Edge, basta clicar no botão verde **Code** $\rightarrow$ aba **Codespaces** $\rightarrow$ **Create codespace on main**.

---

## Perguntas e Respostas para Esgotar o Entendimento

**1. Por que nunca devo enviar a pasta `.venv/` nem `__pycache__/` para o GitHub?**
A pasta `.venv/` contém milhares de arquivos binários compilados especificamente para o sistema operacional Windows da sua máquina. Enviá-la deixaria o repositório lento, gigante e quebrado para quem clonar em **Linux** (como os servidores *runners* do **GitHub Actions**) ou **macOS**. O correto em engenharia de software é ignorar `.venv/` no `.gitignore` e versionar apenas `requirements.txt`, permitindo que qualquer ambiente recrie as dependências de forma limpa.

**2. Qual é a diferença prática entre `git status`, `git add`, `git commit` e `git push`?**
`git status` apenas lê e mostra o estado atual sem alterar nada. `git add` escolhe quais alterações vão entrar na próxima foto (*Staging Area*). `git commit` grava essa foto permanentemente no **seu banco Git local** com um identificador **SHA-1** (*Secure Hash Algorithm 1*) único, autor, data e mensagem. `git push` envia os commits locais pela rede até o servidor remoto no **GitHub** (`origin`), tornando-os visíveis ao outro colaborador e disparando o **GitHub Actions**.

**3. Por que o Microsoft Edge é ideal para a segunda conta (`emirados2000@hotmail.com`)?**
Porque perfis e navegadores diferentes mantêm sessões **HTTP** (*HyperText Transfer Protocol*) e *cookies* de autenticação completamente isolados. Assim você nunca mistura acidentalmente a conta `luizoryone@gmail.com` com a `emirados2000@hotmail.com`, podendo até deixar as duas janelas abertas lado a lado na tela — uma revisando e aprovando o **PR** (*Pull Request*) que a outra acabou de enviar!

**4. Como o GitHub sabe que um commit feito no VS Code Online pertence a `emirados2000@hotmail.com`?**
Quando você faz commit pela interface do `github.dev` ou do GitHub Web, a própria **API** (*Application Programming Interface* — Interface de Programação de Aplicações) do GitHub assina o commit com o nome e o e-mail primário (ou e-mail *noreply* se a privacidade de e-mail estiver ativa nas configurações do GitHub) da conta logada naquele navegador. *Dica:* se quiser que apareça literalmente `emirados2000@hotmail.com` nos logs do [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py), verifique em **Settings $\rightarrow$ Emails** da conta no Edge se a opção *Keep my email addresses private* está desmarcada (ou adicione o endereço *noreply* ao dicionário `PAPEIS_COLABORADORES` em `rastreador_git.py`).

**5. O que acontece se eu esquecer de rodar `git pull` localmente antes de começar uma nova tarefa depois que o Usuário B fez merge na `main`?**
Sua branch `main` local ficará **atrasada** em relação à `origin/main` da nuvem. Se você criar uma nova branch a partir de uma `main` desatualizada, perderá as mudanças recentes do Usuário B e aumentará a chance de conflitos no **PR**. Por isso, a regra de ouro antes de começar qualquer nova tarefa local é sempre: `git checkout main` $\rightarrow$ `git pull origin main` $\rightarrow$ `git checkout -b feat/nova-tarefa`.
