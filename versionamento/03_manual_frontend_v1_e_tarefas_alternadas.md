# 03 · Manual Técnico — Frontend MVP v1 e Roteiro das Primeiras Tarefas Alternadas

## Enunciado da Etapa (Módulos 2 e 3)

Para aprender **versionamento em equipe** e **CI/CD** (*Continuous Integration / Continuous Delivery* — Integração e Entrega Contínua) de forma simples, visual e imediata, a Fase 2 inaugura a camada **Frontend** (*interface visual executada no navegador*) do GasLab na pasta `frontend/`. Este manual explica a arquitetura, os códigos e as tecnologias do **MVP** (*Minimum Viable Product* — Produto Mínimo Viável) v1 e fornece o **roteiro prático passo a passo das duas primeiras tarefas alternadas** entre `emirados2000@hotmail.com` (no **Microsoft Edge** com **VS Code Online**) e `luizoryone@gmail.com` (localmente no **VS Code Desktop**).

> **Referências Cruzadas:** este manual implementa os **Módulos 2 e 3** de [00_planejamento_cicd_e_incrementos.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/00_planejamento_cicd_e_incrementos.md). Ele pressupõe que o repositório já foi publicado no GitHub ([01_manual_setup_git_github_e_dois_usuarios.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/01_manual_setup_git_github_e_dois_usuarios.md)) e protegido pelo **GitHub Actions** ([02_manual_github_actions_cicd.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/02_manual_github_actions_cicd.md)). Após integrar cada tarefa aqui descrita, use o rastreador explicado em [04_manual_rastreador_git_e_logs.md](file:///F:/CURSOEMCURSO/GasLab/versionamento/04_manual_rastreador_git_e_logs.md) para registrar o log das duas contas.

---

## Arquitetura do Frontend MVP v1 (Sem Build, 100% Editável no Navegador)

A pasta `frontend/` foi dividida em três arquivos pequenos com **separação de responsabilidades** (*Separation of Concerns* — princípio de engenharia que isola estrutura, aparência e lógica):

1. **[frontend/index.html](file:///F:/CURSOEMCURSO/GasLab/frontend/index.html)** — escrito em **HTML5** (*HyperText Markup Language* versão 5): define a estrutura semântica da página (`header`, `main`, `section`, `form`, `table`, `footer`), os 5 campos da fatura (`mes`, `anterior`, `atual`, `consumo`, `cobrado`), os botões de exemplo (`Celina` e `G052`), o checkbox obrigatório do **Portão de Confirmação Humana** (`confirmado`) e os marcadores `<!-- INCREMENTO FUTURO ... -->` indicando exatamente onde o Usuário B e o Usuário A farão os próximos módulos.
2. **[frontend/styles.css](file:///F:/CURSOEMCURSO/GasLab/frontend/styles.css)** — escrito em **CSS3** (*Cascading Style Sheets* versão 3): usa variáveis customizadas em `:root` (*CSS Custom Properties*) alinhadas à paleta oficial dos **PDFs** (*Portable Document Format*) do GasLab (`#123347` azul-petróleo, `#00756b` verde-lab, `#78e4d0` menta), **CSS Grid** e **Flexbox** para layout responsivo em telas pequenas (`@media (max-width: 640px)`) e cores semânticas distintas para `CONFERE` (verde) e `DIVERGE` (vermelho).
3. **[frontend/app.js](file:///F:/CURSOEMCURSO/GasLab/frontend/app.js)** — escrito em **JS** (*JavaScript*) Vanilla em modo estrito (`"use strict"`): espelha integralmente o núcleo determinístico de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py):
   - **`REGRAS_2026`** congelado com `Object.freeze(...)`: equivalente em **JS** ao `@dataclass(frozen=True)` do **Python**, protegendo as três faixas (`10 m³` a `300`, até `20 m³` a `400`, acima de `20 m³` a `500`), a parcela fixa (`800` centavos) e a tolerância (`1` centavo).
   - **`validarFatos(fatos)`**: aplica **Regex** (*Regular Expressions* — Expressões Regulares) idênticas às de `motor.py` (`/^2026-(0[1-9]|1[0-2])$/` e `/^[0-9]+\.[0-9]{2}$/`), exige inteiros não negativos (`Number.isInteger`), valida `atual - anterior === consumo` e converte reais para **centavos inteiros** (`Number.parseInt`).
   - **`auditarFatura(fatos, opcoes)`**: bloqueia o cálculo se `confirmado !== true`, executa o mesmo laço degrau por degrau com `Math.min` e `Math.max`, calcula `esperado`, `delta = cobrado - esperado`, classifica `CONFERE` ou `DIVERGE` e devolve um objeto congelado idêntico em espírito ao laudo do Backend.
   - **`iniciarInterface()`**: manipula o **DOM** (*Document Object Model* — representação em árvore dos elementos da página HTML), conectando eventos de clique e submissão, mas só roda quando `typeof document !== "undefined"` — o que permite ao **GitHub Actions** testar `auditarFatura()` diretamente no **Node.js**!

### Como Visualizar o Frontend Localmente Antes ou Depois de Editar

Como o **MVP** (*Minimum Viable Product*) não usa servidor nem compilador, basta abrir [frontend/index.html](file:///F:/CURSOEMCURSO/GasLab/frontend/index.html) com clique duplo no Explorador de Arquivos do Windows — ou usar a extensão **Live Server** no **VS Code** (*Visual Studio Code*) — para interagir imediatamente com o painel no navegador!

---

## Roteiro Prático das Primeiras Tarefas Alternadas (Módulos 2 e 3)

### Tarefa 3B — Usuário B (`emirados2000@hotmail.com`) no Microsoft Edge + VS Code Online

**Objetivo:** fazer a primeira entrega real do Usuário B em uma branch dedicada, sem precisar de Git instalado no PC, acionando o **GitHub Actions** via **PR** (*Pull Request*).

1. No **Microsoft Edge** (logado como `emirados2000@hotmail.com`), abra o repositório `GasLab` no GitHub e pressione **`.`** para abrir o **VS Code Online** (`github.dev`).
2. **Crie a branch de funcionalidade:** clique em `main` no canto inferior esquerdo $\rightarrow$ **Create New Branch...** $\rightarrow$ digite `feat/frontend-preset-consumo-zero` $\rightarrow$ confirme e escolha **Switch to Branch**.
3. **Edite `frontend/index.html`:** logo abaixo do comentário `INCREMENTO FUTURO (Tarefa 3B ...)`, adicione o novo botão de atalho:
   - `<button type="button" class="btn-secundario" id="btn-exemplo-zero">Carregar Consumo Zero (0 m³)</button>`
4. **Edite `frontend/app.js`:**
   - Em `EXEMPLOS_GASLAB`, adicione o preset congelado:
     `zero: Object.freeze({ mes: "2026-01", anterior: 50, atual: 50, consumo: 0, cobrado: "8.00" }),`
   - Dentro de `iniciarInterface()`, logo após os outros dois `addEventListener`, conecte o clique do botão:
     `document.getElementById("btn-exemplo-zero").addEventListener("click", () => carregarExemplo(EXEMPLOS_GASLAB.zero));`
5. **Commit e Push no VS Code Online:** abra a aba **Source Control** (`Ctrl+Shift+G`), escreva a mensagem seguindo **Conventional Commits** (`feat(frontend): adiciona atalho de exemplo consumo zero`), e clique em **Commit & Push**.
6. **Abrir Pull Request (PR):** clique em **Create Pull Request** (ou vá ao GitHub no Edge e clique no banner verde **Compare & pull request**), preencha o checklist carregado automaticamente de `.github/PULL_REQUEST_TEMPLATE.md` marcando `emirados2000@hotmail.com`, e clique em **Create pull request**.
7. **Observe o GitHub Actions em ação:** aguarde os 3 checks (`backend-python-ci`, `frontend-qualidade-ci` e `governanca-pr-e-documentacao`) ficarem verdes na própria tela do **PR**!

---

### Tarefa 3A — Usuário A (`luizoryone@gmail.com`) no GitHub Web + VS Code Desktop

**Objetivo:** revisar e integrar a entrega do Usuário B, sincronizar a máquina local, registrar o log com o rastreador Python e abrir o próximo incremento alternado.

1. **Revisar e aprovar o PR (no navegador do Usuário A `luizoryone@gmail.com`):** abra o **PR** enviado por `emirados2000@hotmail.com`, clique na aba **Files changed** (Arquivos alterados) para inspecionar linha a linha o **diff** (*difference* — comparação visual entre versão antiga em vermelho e nova em verde), clique em **Review changes** $\rightarrow$ **Approve** (ou deixe um comentário construtivo) e conclua com **Squash and merge** ou **Create a merge commit**, apagando a branch remota já integrada (**Delete branch**).
2. **Sincronizar a máquina local e auditar o log (no PowerShell do VS Code Desktop):**

```powershell
# Garante que voce esta na branch main local
git checkout main

# Baixa o commit integrado do Usuario B da nuvem para sua maquina local
git pull origin main

# Executa o rastreador Python para enxergar ambos os e-mails no historico e atualizar os logs
python rastreador_git.py
```

3. **Iniciar o próximo incremento alternado (Tema Alto Contraste / Escuro):**

```powershell
# Cria uma nova branch limpa a partir da main atualizada
git checkout -b feat/frontend-tema-escuro
```

   - Adicione um botão alternador de tema em `frontend/index.html`, uma classe `.tema-escuro` redefinindo as variáveis de `:root` em `frontend/styles.css` e o evento de alternância em `frontend/app.js`.
   - Teste abrindo `frontend/index.html` no navegador, valide com `python -m unittest -v`, faça commit e push (`git push -u origin feat/frontend-tema-escuro`), abra o **PR** e deixe o **Usuário B (`emirados2000@hotmail.com`)** revisar e aprovar no Microsoft Edge!

---

## Perguntas e Respostas para Esgotar o Entendimento

**1. Por que o Frontend usa `Object.freeze()` em JavaScript se o Backend já usa `@dataclass(frozen=True)` em Python?**
Para manter **simetria de contrato** entre as duas camadas: tanto em Python quanto em **JS** (*JavaScript*), as regras tarifárias (`REGRAS_2026`) e os fatos auditados não devem sofrer mutação acidental durante a execução. Com `"use strict"`, tentar sobrescrever uma propriedade de um objeto congelado lança `TypeError` imediatamente, expondo bugs cedo.

**2. Por que o cálculo no Frontend também trabalha em centavos inteiros (`10300`) em vez de reais decimais (`103.00`)?**
Porque o **JavaScript** representa números no padrão **IEEE 754** (*Institute of Electrical and Electronics Engineers 754* — ponto flutuante binário de 64 bits), no qual operações aparentemente simples como `0.1 + 0.2` resultam em `0.30000000000000004`. Como a regra `N04.2` decide `CONFERE` versus `DIVERGE` com precisão exata de **1 centavo**, calcular tudo em inteiros (`Number.parseInt`) garante exatidão absoluta igual à de [motor.py](file:///F:/CURSOEMCURSO/GasLab/motor.py).

**3. Qual é a diferença entre `Create a merge commit` e `Squash and merge` ao aprovar um Pull Request no GitHub?**
**Create a merge commit** preserva todos os commits individuais da branch de funcionalidade no histórico e cria um commit extra unindo as duas linhas (excelente para enxergar visualmente quem fez cada passo). **Squash and merge** compacta todos os commits da branch em um único commit limpo na `main` (excelente quando a branch teve muitos commits pequenos de ajuste como "corrige espaço" ou "tenta de novo"). Em ambos os casos, a autoria do colaborador é preservada.

**4. O Frontend atual já conversa diretamente com `motor.py` por meio de uma API HTTP?**
Ainda não nesta **v1.0** — e isso é intencional! Manter a **v1.0** 100% estática (**HTML + CSS + JS** puro) permite que ela seja aberta localmente sem servidor e publicada gratuitamente no **GitHub Pages** no Módulo 6, enquanto a paridade matemática com `motor.py` é garantida automaticamente pelo **CI** (*Continuous Integration*) em `.github/workflows/ci-gaslab.yml`. Em uma futura Fase 3, pode-se opcionalmente expor `motor.py` via **API** (*Application Programming Interface*) **REST** (*Representational State Transfer*) em Python (ex.: **FastAPI**).

**5. Por que o Usuário B deve apagar a branch `feat/frontend-preset-consumo-zero` depois que o PR for aprovado?**
Porque branches de funcionalidade são **efêmeras** (*short-lived branches*): depois que seu código já foi integrado na `main`, mantê-las abertas polui a lista de branches do repositório e confunde o time sobre o que ainda está em andamento (*WIP* — *Work In Progress*) versus o que já foi concluído. O histórico dos commits nunca se perde ao apagar a branch já integrada.
