# 01B · Manual Prático de Treino — Inicialização do Git, Criação do Repositório e Primeiras Verificações

## Enunciado Geral do Treino

Este manual é um **caderno prático de treinamento guiado** criado para que você execute, observe e domine com segurança cada comando desde o segundo zero (antes mesmo de existir um repositório **Git**) até o momento em que o projeto **GasLab** está publicado no **GitHub**, validado na nuvem pelo **GitHub Actions** e auditado localmente pelo script [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py).

Para cada comando você encontrará: **o enunciado**, **onde executar**, **para que serve**, **por que é necessário**, **o comando comentado**, **o que observar na saída esperada** e **perguntas e respostas** para fixar o conceito.

> **Referências Cruzadas:** este treino aprofunda e operacionaliza o **Módulo 0** de [00_planejamento_cicd_e_incrementos.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/00_planejamento_cicd_e_incrementos.md) e complementa [01_manual_setup_git_github_e_dois_usuarios.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md). Ao terminar o Bloco 5 abaixo, você estará 100% pronto para ativar as proteções de [02_manual_github_actions_cicd.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md), iniciar as tarefas alternadas de [03_manual_frontend_v1_e_tarefas_alternadas.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md) e acompanhar os logs com [04_manual_rastreador_git_e_logs.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md).

---

## Organograma do Ciclo de Treino Inicial (Do Zero ao Primeiro Push Verificado)

```mermaid
flowchart TD
    B1["Bloco 1: Pre-Verificacoes (Onde estou, Git instalado, identidade, .gitignore)"] --> B2["Bloco 2: Inicializacao (git init -b main + config local)"]
    B2 --> B3["Bloco 3: Verificacoes Locais e Primeiro Commit (status, check-ignore, add, commit, log)"]
    B3 --> B4["Bloco 4: Criacao no GitHub e Vinculacao (origin + git push -u origin main)"]
    B4 --> B5["Bloco 5: Primeiras Verificacoes Pos-Publicacao (branch -vv, ls-remote, Actions CI, rastreador_git.py)"]
```

---

## Bloco 1 — Pré-Verificações Antes de Inicializar o Git

### Enunciado
Antes de inicializar qualquer **VCS** (*Version Control System* — Sistema de Controle de Versão), um engenheiro de software sempre verifica **onde está no sistema de arquivos**, **se a ferramenta está instalada**, **qual identidade está configurada** e **se a pasta já pertence ou não a um repositório Git** (evitando criar um repositório dentro de outro por acidente).

### Onde, Para Quê e Por Quê
- **Onde:** terminal integrado **PowerShell** do **VS Code** (*Visual Studio Code* — **IDE**, *Integrated Development Environment* / Ambiente de Desenvolvimento Integrado), obrigatoriamente aberto na pasta raiz `F:\CURSOEMCURSO\GasLab`.
- **Para quê:** confirmar pré-condições do ambiente antes de criar a pasta oculta `.git/`.
- **Por quê:** inicializar o Git na pasta errada (por exemplo em `C:\Users\LUIZ` ou `F:\CURSOEMCURSO`) tentaria versionar pastas inteiras fora do projeto.

### Comandos Comentados

```powershell
# 1. Confirma em qual pasta exata o terminal esta posicionado (Get-Location / pwd)
Get-Location

# 2. Confirma que o Git esta instalado e exibe sua versao
git --version

# 3. Consulta as configuracoes globais de nome e e-mail do seu computador
git config --global user.name
git config --global user.email

# 4. Verifica se esta pasta ja e um repositorio Git (esperado ANTES do init: erro 'not a git repository')
git status

# 5. Confirma que o arquivo .gitignore existe na raiz para proteger .venv/ e __pycache__/
Test-Path .gitignore
```

**O que observar na saída esperada:**
- `Get-Location` deve mostrar exatamente `F:\CURSOEMCURSO\GasLab`.
- `git --version` mostra algo como `git version 2.55.0.windows.3`.
- `git config --global` mostra `luizoryone` e `luizoryone@gmail.com`.
- `git status` devolve `fatal: not a git repository` — **isso é ótimo neste momento**, pois prova que o terreno está limpo para o passo seguinte!
- `Test-Path .gitignore` devolve `True`.

### Perguntas e Respostas — Bloco 1

**1. O que acontece se eu rodar `git init` na pasta pai (`F:\CURSOEMCURSO`) por engano?**
O Git começaria a tentar rastrear todos os cursos e pastas dentro de `F:\CURSOEMCURSO`, misturando projetos diferentes. Por isso checar `Get-Location` antes é obrigatório.

**2. Qual a diferença entre `git config --global` e `git config --local`?**
`--global` vale como padrão para todos os repositórios do seu usuário no Windows (salvo em `C:\Users\LUIZ\.gitconfig`). `--local` vale **apenas** dentro do repositório atual (salvo em `.git/config`) e tem prioridade sobre o global.

---

## Bloco 2 — Inicialização do Repositório Git e Configuração Local

### Enunciado
Transformar a pasta comum `F:\CURSOEMCURSO\GasLab` em um repositório **Git** ativo com a branch principal nomeada `main`, configurando identidade local e tratamento de quebras de linha no Windows.

### Onde, Para Quê e Por Quê
- **Onde:** terminal **PowerShell** em `F:\CURSOEMCURSO\GasLab`.
- **Para quê:** criar a estrutura interna `.git/`, definir `main` como branch inicial e fixar a autoria do **Usuário A** (`luizoryone@gmail.com`).
- **Por quê:** padronizar o nome `main` evita divergência com o padrão do **GitHub**, e configurar `core.autocrlf` evita alertas desnecessários entre Windows (**CRLF** — *Carriage Return + Line Feed*) e servidores **Linux** do **GitHub Actions** (**LF** — *Line Feed*).

### Comandos Comentados

```powershell
# 1. Inicializa o repositorio Git criando a branch inicial ja chamada 'main'
git init -b main

# 2. Fixa nome e e-mail localmente apenas para o GasLab (garante autoria do Usuario A)
git config --local user.name "luizoryone"
git config --local user.email "luizoryone@gmail.com"

# 3. Confere como o Git trata quebras de linha no Windows (recomendado no Windows: true)
git config --local core.autocrlf true

# 4. Inspeciona todas as configuracoes locais gravadas em .git/config
git config --list --local

# 5. Confirma visualmente que a pasta oculta .git foi criada dentro da raiz
Get-ChildItem -Force .git
```

**O que observar na saída esperada:**
- `Initialized empty Git repository in F:/CURSOEMCURSO/GasLab/.git/`
- `git config --list --local` exibirá `user.name=luizoryone`, `user.email=luizoryone@gmail.com` e `core.autocrlf=true`.
- A pasta `.git/` aparecerá contendo `HEAD`, `config`, `objects/`, `refs/` — esse é o "cérebro" do Git (nunca edite arquivos dentro de `.git/objects/` manualmente).

### Perguntas e Respostas — Bloco 2

**1. O comando `git init -b main` já cria o primeiro commit?**
Não! Ele cria apenas um repositório **vazio** cujo ponteiro `HEAD` (indicador de posição atual) aponta para uma branch `main` ainda "por nascer" (*unborn branch*). A branch `main` passa a ter um **hash SHA-1** (*Secure Hash Algorithm 1* — identificador criptográfico único de 40 caracteres hexadecimais) somente após o primeiro `git commit`.

**2. Por que `core.autocrlf true` é importante quando vou colaborar com o Microsoft Edge / VS Code Online e GitHub Actions?**
Porque editores no Windows costumam salvar finais de linha como **CRLF** (`\r\n`), enquanto o **VS Code Online (`github.dev`)** e os servidores **Linux** do **GitHub Actions** usam **LF** (`\n`). Com `core.autocrlf true`, o Git converte automaticamente para **LF** ao gravar no repositório e volta para **CRLF** no seu disco Windows, impedindo que um arquivo inteiro pareça "alterado" só por causa de quebras de linha invisíveis.

---

## Bloco 3 — Comandos de Verificação Local, Staging e Primeiro Commit

### Enunciado
Antes de registrar a primeira fotografia do projeto, é essencial **auditar exatamente o que o Git vai incluir e o que o `.gitignore` está bloqueando**, preparar os arquivos na **Staging Area** (Área de Preparação) e consolidar o primeiro commit verificável.

### Onde, Para Quê e Por Quê
- **Onde:** terminal **PowerShell** em `F:\CURSOEMCURSO\GasLab`.
- **Para quê:** conferir filtros do `.gitignore`, adicionar arquivos com controle consciente, registrar o primeiro commit e testar a leitura do histórico tanto pelo Git quanto pelo nosso [rastreador_git.py](file:///F:/CURSOEMCURSO/GasLab/rastreador_git.py).
- **Por quê:** validar o `.gitignore` **antes** do primeiro `git add .` impede que gigabytes de `.venv/` entrem no histórico do Git por acidente.

### Comandos Comentados

```powershell
# 1. Verifica quais arquivos estao sendo vistos pelo Git (forma completa)
git status

# 2. Forma compacta do status (otima para leitura rapida: '??' = arquivo novo nao rastreado)
git status -s

# 3. Testa explicitamente SE e POR QUAL REGRA o .gitignore esta bloqueando .venv/ e __pycache__/
git check-ignore -v .venv/ __pycache__/

# 4. Move todos os arquivos validos do projeto para a Staging Area (Area de Preparacao)
git add .

# 5. Verifica novamente o status: agora os arquivos aparecem em verde como 'new file' (prontos para commit)
git status

# 6. Grava o primeiro commit oficial seguindo o padrao Conventional Commits
git commit -m "feat: inicializa GasLab fase 2 com CI/CD GitHub Actions, frontend MVP v1 e rastreador Git"

# 7. Verifica se a arvore de trabalho ficou limpa ('nothing to commit, working tree clean')
git status

# 8. Exibe o historico de commits de forma visual (hash curto, referencias e mensagem)
git log --oneline --graph --decorate

# 9. Inspeciona quantos arquivos e linhas entraram exatamente nesse primeiro commit
git show --stat HEAD

# 10. Executa o seu rastreador Python para ver o primeiro log real salvo em versionamento/logs/
python rastreador_git.py
```

**O que observar na saída esperada:**
- `git check-ignore -v .venv/ __pycache__/` mostrará exatamente a linha do `.gitignore` que bloqueou cada pasta (ex.: `.gitignore:2:.venv/  .venv/`).
- Após `git commit`, `git status` deve dizer `On branch main` e `nothing to commit, working tree clean`.
- `git log --oneline --graph --decorate` exibirá `* <hash7> (HEAD -> main) feat: inicializa GasLab...`.
- `python rastreador_git.py` agora mostrará `Branch atual: main`, `Commits listados no historico: 1`, `luizoryone@gmail.com: 1 commit(s)` e atualizará [historico_branches.json](file:///F:/CURSOEMCURSO/GasLab/versionamento/logs/historico_branches.json) e [log_status_atual.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/logs/log_status_atual.md).

### Perguntas e Respostas — Bloco 3

**1. Para que serve o comando `git check-ignore -v` se eu já consigo olhar `git status`?**
Quando o projeto tem muitos arquivos, `git check-ignore -v <caminho>` dá prova direta e imediata de que um arquivo ou pasta sensível/pesada está realmente ignorada, dizendo inclusive **qual arquivo `.gitignore` e qual número de linha** aplicou a regra.

**2. Por que depois de rodar `python rastreador_git.py` no passo 10 o `git status` pode mostrar arquivos modificados em `versionamento/logs/`?**
Porque `rastreador_git.py` atualizou o carimbo de data/hora (`gerado_em`) e o novo commit em `versionamento/logs/historico_branches.json` e `versionamento/logs/log_status_atual.md`! Isso é comportamento normal: você pode deixá-los como registro local ou, quando quiser salvar um marco de log, fazer um commit curto `docs(logs): atualiza log inicial`.

**3. Qual a diferença entre `git log` e `git show --stat HEAD`?**
`git log` mostra a **lista cronológica** dos commits. `git show --stat HEAD` abre o **raio-X interno** do último commit (`HEAD`), mostrando autor, data, mensagem e cada arquivo adicionado/modificado com a contagem de linhas (`+` e `-`).

---

## Bloco 4 — Criação do Repositório no GitHub e Vinculação Remota (`origin`)

### Enunciado
Criar o repositório remoto na nuvem do **GitHub** (vazio, sem conflitar com o histórico local), conectá-lo ao seu repositório local com o apelido `origin` e enviar a branch `main` pela primeira vez.

### Onde, Para Quê e Por Quê
- **Onde:** Parte A no navegador principal logado como `luizoryone@gmail.com` (`https://github.com`); Parte B no terminal **PowerShell** em `F:\CURSOEMCURSO\GasLab`.
- **Para quê:** disponibilizar o código na nuvem, habilitar o **GitHub Actions** e permitir que a segunda conta (`emirados2000@hotmail.com`) acesse o projeto no **Microsoft Edge**.
- **Por quê:** o Git é distribuído — até você rodar `git push`, todo o histórico existe apenas no seu disco `F:`.

### Parte A — Criação no GitHub Web (`luizoryone@gmail.com`)
1. Clique em **+** (canto superior direito) $\rightarrow$ **New repository**.
2. Em **Repository name**, digite `GasLab`.
3. Em **Description**, escreva: `GasLab - Laboratorio deterministico, IA controlada, Frontend MVP e CI/CD com GitHub Actions`.
4. Escolha **Public** (recomendado para usar **GitHub Pages** gratuitamente no Módulo 6 e ter **GitHub Actions** ilimitado em repositórios públicos).
5. **Atenção crítica:** deixe **DESMARCADAS** as opções *Add a README file*, *Add .gitignore* e *Choose a license* — o repositório remoto precisa nascer **100% vazio** para receber sua branch `main` local sem conflito de históricos desconexos!
6. Clique em **Create repository** e copie a **URL** (*Uniform Resource Locator*) **HTTPS** (*HyperText Transfer Protocol Secure*), no formato `https://github.com/SEU_USUARIO/GasLab.git`.

### Parte B — Comandos Comentados no Terminal Local (`F:\CURSOEMCURSO\GasLab`)

```powershell
# 1. Registra o endereco remoto no Git local com o apelido padrao 'origin'
# (Substitua SEU_USUARIO pelo seu nome de usuario exato do GitHub!)
git remote add origin https://github.com/SEU_USUARIO/GasLab.git

# 2. Confere se as URLs de busca (fetch) e envio (push) foram registradas corretamente
git remote -v

# 3. Envia a branch 'main' para o GitHub e configura o rastreamento automatico (-u / --set-upstream)
git push -u origin main
```

**O que observar na saída esperada:**
- Na primeira vez, o **GCM** (*Git Credential Manager* — Gerenciador de Credenciais do Git) pode abrir uma janela do navegador pedindo autorização com a conta `luizoryone@gmail.com`.
- Ao concluir, o terminal exibirá `* [new branch] main -> main` e `branch 'main' set up to track 'origin/main'`.

### Perguntas e Respostas — Bloco 4

**1. O que é `origin`? É uma palavra reservada obrigatória do Git?**
Não é obrigatória, mas é a **convenção universal** da indústria para apelidar o repositório remoto principal. Em vez de digitar `https://github.com/SEU_USUARIO/GasLab.git` em todo comando, você digita apenas `origin`.

**2. Por que deixar o repositório no GitHub vazio (sem README e sem .gitignore)?**
Se você marcar "Add a README" no GitHub, a nuvem cria automaticamente um commit inicial diferente do seu commit local. Ao tentar `git push`, o Git rejeitaria com `non-fast-forward` (históricos divergentes). Criando vazio, o primeiro `git push -u origin main` encaixa perfeitamente sem atrito.

**3. Qual a diferença entre conectar via HTTPS e via SSH?**
**HTTPS** (*HyperText Transfer Protocol Secure*) usa porta web padrão `443` e autentica facilmente no Windows via **GCM** (*Git Credential Manager*) com login no navegador — ideal para começar rápido. **SSH** (*Secure Shell*) usa um par de chaves criptográficas (pública no GitHub e privada no seu PC) e é muito usada em ambientes **Linux** ou corporativos sem janela gráfica.

---

## Bloco 5 — Primeiras Verificações Pós-Publicação (Local, Nuvem e CI/CD)

### Enunciado
Publicar o código não encerra a etapa: em engenharia profissional, toda entrega é seguida de **verificação de integridade ponta a ponta** no terminal local, na interface web do **GitHub** e na aba **Actions** do pipeline de **CI** (*Continuous Integration*).

### Onde, Para Quê e Por Quê
- **Onde:** terminal **PowerShell** em `F:\CURSOEMCURSO\GasLab` + navegador no repositório do **GitHub**.
- **Para quê:** comprovar que local e remoto estão 100% sincronizados, que o `.gitignore` funcionou na nuvem, que o workflow `.github/workflows/ci-gaslab.yml` passou nos 3 jobs e que a 2ª conta está pronta.
- **Por quê:** garante uma base confiável (*green main* — branch principal sempre verde) antes de qualquer alteração em equipe.

### Comandos Comentados de Verificação Local

```powershell
# 1. Confere branch ativa, ultimo commit e vinculo exato com [origin/main]
git branch -vv

# 2. Lista todas as branches (locais e referencias remotas)
git branch -a

# 3. Consulta diretamente no servidor do GitHub quais branches existem la agora
git ls-remote --heads origin

# 4. Mostra detalhes completos da conexao com 'origin' (branch padrao, fetch e push)
git remote show origin

# 5. Mostra o grafo de commits mostrando que HEAD, main e origin/main apontam para o mesmo hash
git log --all --oneline --graph --decorate -n 5

# 6. Roda a suite completa de testes Python localmente (15 testes)
python -m unittest -v

# 7. Atualiza os logs do rastreador agora ja incluindo 'remotes/origin/main'
python rastreador_git.py
```

### Checklist de Verificação na Nuvem (GitHub Web)
1. **Aba Code:** confirme que aparecem `motor.py`, `frontend/`, `versionamento/`, `.github/`, `rastreador_git.py` e **NÃO aparecem** `.venv/` nem `__pycache__/`.
2. **Aba Actions:** clique na primeira execução do workflow **"GasLab CI/CD - Validacao de Backend, Frontend e Governanca"** e verifique se os três círculos ficaram **verdes**:
   - `Backend Python (Motor, Busca, Rastreador e Testes)`
   - `Frontend MVP (HTML, CSS e JavaScript)`
   - `Governanca de Documentacao e Resumo CI` (role para baixo e veja o cartão **Resumo da Execucao CI/CD do GasLab** publicado pelo `$GITHUB_STEP_SUMMARY`!).
3. **Configuração da Segunda Conta (`emirados2000@hotmail.com`):** lembre-se da regra importante sobre contas GitHub — para simular **aprovação cruzada de Pull Requests** (*Require approvals: 1*) e dois `@usuarios` reais no **Microsoft Edge**, `emirados2000@hotmail.com` deve ser uma **conta GitHub independente** (não apenas um e-mail secundário dentro da conta `luizoryone`), convidada em **Settings $\rightarrow$ Collaborators**.

### Perguntas e Respostas — Bloco 5

**1. O que significa ver `(HEAD -> main, origin/main)` no `git log`?**
Significa sincronização perfeita! `HEAD -> main` é a posição da sua máquina local; `origin/main` é a última posição conhecida do servidor no GitHub. Quando ambos estão colados no mesmo commit, não há nada pendente nem para enviar (`push`) nem para baixar (`pull`).

**2. Para que serve `git branch -vv` com dois `v`?**
Um único `-v` mostra o último commit de cada branch; dois `-vv` (*very verbose*) adicionam entre colchetes qual branch remota está vinculada (`[origin/main]`) e avisam imediatamente se você está `[ahead 1]` (1 commit à frente, precisa de `push`) ou `[behind 1]` (1 commit atrás, precisa de `pull`).

---

## Bloco 6 — Caixa de Primeiros Socorros (Erros Comuns no Treino e Como Corrigir)

Durante o treinamento prático, errar um comando faz parte do aprendizado. Guarde estes cinco comandos de correção segura:

```powershell
# Cenario 1: Voce digitou errado a URL do 'origin' (ex.: erro de digitacao no nome do usuario)
git remote set-url origin https://github.com/USUARIO_CORRETO/GasLab.git

# Cenario 2: Voce deu 'git add .' mas percebeu que nao queria incluir um arquivo especifico no commit
git restore --staged caminho/do/arquivo.txt

# Cenario 3: Voce errou a mensagem do ultimo commit ANTES de fazer git push
git commit --amend -m "feat: mensagem corrigida corretamente"

# Cenario 4: Voce quer desfazer alteracoes locais em um arquivo que ainda nao foi comitado
git restore caminho/do/arquivo.txt

# Cenario 5: Voce criou o repositorio no GitHub com README por engano e o push foi rejeitado
# Baixa o historico remoto integrando por rebase antes de enviar:
git pull origin main --rebase --allow-unrelated-histories
git push -u origin main
```

---

## Exercício Final de Fixação (Autoavaliação Antes de Avançar ao Módulo 1)

Sem consultar as respostas acima, tente explicar em voz alta (e depois valide pelos Blocos 1 a 5):
1. Por que verificamos `Get-Location` e `git check-ignore -v .venv/` antes de `git add .`?
2. Qual a diferença entre `Working Directory`, `Staging Area` e `Repository`?
3. O que faz a flag `-u` em `git push -u origin main`?
4. Por que `HEAD -> main, origin/main` no mesmo commit indica sincronização completa?
5. Por que `emirados2000@hotmail.com` precisa ser uma conta GitHub separada (e não apenas e-mail secundário) para aprovar **PRs** (*Pull Requests*) de `luizoryone@gmail.com`?

Concluídas todas as verificações do Bloco 5 com os **3 jobs verdes no GitHub Actions**, avance para o **Módulo 1** (proteção da branch `main`) em [02_manual_github_actions_cicd.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md) e, em seguida, execute sua primeira tarefa no **Microsoft Edge + VS Code Online** pelo [03_manual_frontend_v1_e_tarefas_alternadas.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/03_manual_frontend_v1_e_tarefas_alternadas.md).
