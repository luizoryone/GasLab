"""Rastreador de branches, trabalho em andamento e log historico do GasLab (Fase 2 - CI/CD).

Usa apenas a biblioteca padrao do Python para consultar o Git local, identificar o que esta
sendo feito na branch atual, listar o log do que ja foi entregue pelos dois colaboradores
(luizoryone@gmail.com e emirados2000@hotmail.com) e gravar relatorios em versionamento/logs/.
"""

from __future__ import annotations

import argparse
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

RAIZ_PADRAO = Path(__file__).resolve().parent

PAPEIS_COLABORADORES = {
    "luizoryone@gmail.com": "Usuario A · Mantenedor Local (VS Code Desktop)",
    "emirados2000@hotmail.com": "Usuario B · Colaborador Remoto (Edge / VS Code Online)",
}

SEPARADOR_CAMPO = "\x1f"


def identificar_papel(email: str) -> str:
    """Mapeia o e-mail de autoria Git para o papel didatico na equipe do GasLab."""
    return PAPEIS_COLABORADORES.get(email.strip().lower(), "Outro colaborador")


def executar_git(args: list[str], raiz: Path) -> subprocess.CompletedProcess[str]:
    """Executa um subcomando Git no diretorio alvo com decodificacao UTF-8 segura."""
    return subprocess.run(
        ["git", *args],
        cwd=str(raiz),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def _parsear_commits(saida: str) -> list[dict[str, str]]:
    """Converte linhas formatadas de git log em dicionarios estruturados."""
    commits: list[dict[str, str]] = []
    for linha in saida.splitlines():
        if not linha.strip():
            continue
        partes = linha.split(SEPARADOR_CAMPO)
        if len(partes) < 7:
            continue
        hash_full, hash_curto, autor, email, data_iso, refs, mensagem = partes[:7]
        commits.append(
            {
                "hash": hash_full,
                "hash_curto": hash_curto,
                "autor": autor,
                "email": email,
                "papel": identificar_papel(email),
                "data": data_iso,
                "referencias": refs.strip(),
                "mensagem": mensagem,
            }
        )
    return commits


def _coletar_commits_log(raiz: Path, argumentos_extras: list[str]) -> list[dict[str, str]]:
    formato = SEPARADOR_CAMPO.join(["%H", "%h", "%an", "%ae", "%aI", "%D", "%s"])
    res = executar_git(["log", *argumentos_extras, f"--pretty=format:{formato}"], raiz)
    if res.returncode != 0:
        return []
    return _parsear_commits(res.stdout)


def coletar_estado_repositorio(raiz: Path = RAIZ_PADRAO, limite: int = 25) -> dict:
    """Coleta branch atual, mudancas em andamento e historico de commits ja concluidos."""
    agora = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    checar = executar_git(["rev-parse", "--is-inside-work-tree"], raiz)

    if checar.returncode != 0 or checar.stdout.strip().lower() != "true":
        return {
            "gerado_em": agora,
            "repositorio": str(raiz),
            "inicializado": False,
            "mensagem": (
                "Este diretorio ainda nao e um repositorio Git inicializado. "
                "Siga o manual versionamento/01_manual_setup_git_github_e_dois_usuarios.md "
                "para executar 'git init -b main' e realizar o primeiro commit."
            ),
            "branch_atual": None,
            "branches": [],
            "remotos": [],
            "em_andamento": {"em_staging": [], "modificados": [], "nao_rastreados": []},
            "commits_exclusivos_da_branch": [],
            "historico_concluido": [],
            "resumo_colaboradores": {},
        }

    branch_atual = executar_git(["branch", "--show-current"], raiz).stdout.strip() or "(HEAD destacado)"

    branches_raw = executar_git(["branch", "-a", "--format=%(refname:short)"], raiz)
    branches = [b.strip() for b in branches_raw.stdout.splitlines() if b.strip()]

    remotos_raw = executar_git(["remote", "-v"], raiz)
    remotos = [r.strip() for r in remotos_raw.stdout.splitlines() if r.strip()]

    status_raw = executar_git(["status", "--porcelain=v1"], raiz)
    em_staging: list[str] = []
    modificados: list[str] = []
    nao_rastreados: list[str] = []

    for linha in status_raw.stdout.splitlines():
        if len(linha) < 4:
            continue
        codigo_x, codigo_y, caminho = linha[0], linha[1], linha[3:]
        if codigo_x == "?" and codigo_y == "?":
            nao_rastreados.append(caminho)
        else:
            if codigo_x not in (" ", "?"):
                em_staging.append(f"[{codigo_x}] {caminho}")
            if codigo_y not in (" ", "?"):
                modificados.append(f"[{codigo_y}] {caminho}")

    commits_exclusivos: list[dict[str, str]] = []
    existe_main = executar_git(["rev-parse", "--verify", "main"], raiz).returncode == 0
    if existe_main and branch_atual not in ("main", "(HEAD destacado)"):
        commits_exclusivos = _coletar_commits_log(raiz, ["main..HEAD"])

    historico = _coletar_commits_log(raiz, ["--all", f"-n{limite}"])

    resumo_colaboradores: dict[str, dict[str, object]] = {}
    for c in historico:
        chave = c["email"].lower()
        if chave not in resumo_colaboradores:
            resumo_colaboradores[chave] = {
                "autor": c["autor"],
                "papel": c["papel"],
                "total_commits": 0,
                "ultimo_commit": c["data"],
            }
        resumo_colaboradores[chave]["total_commits"] = int(resumo_colaboradores[chave]["total_commits"]) + 1

    return {
        "gerado_em": agora,
        "repositorio": str(raiz),
        "inicializado": True,
        "branch_atual": branch_atual,
        "branches": branches,
        "remotos": remotos,
        "em_andamento": {
            "em_staging": em_staging,
            "modificados": modificados,
            "nao_rastreados": nao_rastreados,
        },
        "commits_exclusivos_da_branch": commits_exclusivos,
        "historico_concluido": historico,
        "resumo_colaboradores": resumo_colaboradores,
    }


def formatar_relatorio_markdown(dados: dict) -> str:
    """Gera um relatorio legivel em Markdown do estado atual e do historico de commits."""
    linhas = [
        "# Log de Rastreamento de Branches e Entregas — GasLab (Fase 2)",
        "",
        f"- **Gerado em:** `{dados['gerado_em']}`",
        f"- **Repositorio:** `{dados['repositorio']}`",
        f"- **Git Inicializado:** `{'Sim' if dados['inicializado'] else 'Nao'}`",
        "",
    ]

    if not dados["inicializado"]:
        linhas.append(f"> **Aviso:** {dados['mensagem']}")
        return "\n".join(linhas) + "\n"

    linhas.extend(
        [
            "## 1. Branch Atual e Estrutura de Branches",
            "",
            f"- **Branch ativa:** `{dados['branch_atual']}`",
            f"- **Branches encontradas ({len(dados['branches'])}):** "
            + (", ".join(f"`{b}`" for b in dados["branches"]) if dados["branches"] else "_nenhuma_"),
            f"- **Remotos configurados:** {len(dados['remotos'])} entradas",
            "",
            "## 2. O Que Esta Sendo Feito Agora (Trabalho em Andamento)",
            "",
        ]
    )

    andamento = dados["em_andamento"]
    linhas.append(f"- **Preparados para commit (Staging):** {len(andamento['em_staging'])}")
    for item in andamento["em_staging"]:
        linhas.append(f"  - `{item}`")

    linhas.append(f"- **Modificados sem Staging:** {len(andamento['modificados'])}")
    for item in andamento["modificados"]:
        linhas.append(f"  - `{item}`")

    linhas.append(f"- **Arquivos novos (Nao rastreados):** {len(andamento['nao_rastreados'])}")
    for item in andamento["nao_rastreados"]:
        linhas.append(f"  - `{item}`")

    linhas.extend(["", "### Commits Exclusivos da Branch Atual (Ainda Nao Integrados na `main`)", ""])
    if dados["commits_exclusivos_da_branch"]:
        for c in dados["commits_exclusivos_da_branch"]:
            linhas.append(f"- `{c['hash_curto']}` ({c['data']}) **{c['email']}** — {c['mensagem']}")
    else:
        linhas.append("- _Nenhum commit exclusivo pendente em relacao a branch `main`._")

    linhas.extend(["", "## 3. Resumo de Colaboracao Entre Contas", ""])
    if dados["resumo_colaboradores"]:
        linhas.append("| E-mail | Papel na Equipe | Commits | Ultimo Commit |")
        linhas.append("|---|---|---:|---|")
        for email, info in dados["resumo_colaboradores"].items():
            linhas.append(
                f"| `{email}` | {info['papel']} | {info['total_commits']} | `{info['ultimo_commit']}` |"
            )
    else:
        linhas.append("_Ainda nao ha commits registrados._")

    linhas.extend(["", "## 4. Log Historico do Que Ja Foi Feito", ""])
    if dados["historico_concluido"]:
        linhas.append("| Hash | Data | E-mail | Branches / Refs | Mensagem |")
        linhas.append("|---|---|---|---|---|")
        for c in dados["historico_concluido"]:
            refs = c["referencias"] or "-"
            msg = c["mensagem"].replace("|", "\\|")
            linhas.append(f"| `{c['hash_curto']}` | `{c['data']}` | `{c['email']}` | `{refs}` | {msg} |")
    else:
        linhas.append("_Nenhum commit encontrado no historico._")

    return "\n".join(linhas) + "\n"


def salvar_logs(dados: dict, raiz: Path = RAIZ_PADRAO) -> tuple[Path, Path]:
    """Grava os relatorios JSON e Markdown em versionamento/logs/."""
    pasta_logs = raiz / "versionamento" / "logs"
    pasta_logs.mkdir(parents=True, exist_ok=True)
    caminho_json = pasta_logs / "historico_branches.json"
    caminho_md = pasta_logs / "log_status_atual.md"

    caminho_json.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    caminho_md.write_text(formatar_relatorio_markdown(dados), encoding="utf-8")
    return caminho_json, caminho_md


def imprimir_resumo_terminal(dados: dict) -> None:
    """Imprime um resumo objetivo no terminal para consulta rapida."""
    print("=== GASLAB · RASTREADOR DE BRANCHES E LOG GIT ===")
    print("Gerado em:", dados["gerado_em"])
    if not dados["inicializado"]:
        print("Status: Repositorio Git ainda nao inicializado.")
        print("Orientacao:", dados["mensagem"])
        return

    andamento = dados["em_andamento"]
    print(f"Branch atual: {dados['branch_atual']} | Total de branches: {len(dados['branches'])}")
    print(
        "Em andamento -> "
        f"staging: {len(andamento['em_staging'])}, "
        f"modificados: {len(andamento['modificados'])}, "
        f"nao rastreados: {len(andamento['nao_rastreados'])}"
    )
    print(f"Commits exclusivos da branch (vs main): {len(dados['commits_exclusivos_da_branch'])}")
    print(f"Commits listados no historico: {len(dados['historico_concluido'])}")
    for email, info in dados["resumo_colaboradores"].items():
        print(f"  - {email} ({info['papel']}): {info['total_commits']} commit(s)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Consulta a branch atual, alteracoes em andamento e log historico Git do GasLab."
    )
    parser.add_argument("--limite", type=int, default=25, help="Numero maximo de commits no historico (padrao: 25).")
    parser.add_argument("--caminho", type=Path, default=RAIZ_PADRAO, help="Diretorio do repositorio Git.")
    parser.add_argument(
        "--sem-salvar",
        action="store_true",
        help="Apenas exibe o resumo no terminal sem gravar arquivos em versionamento/logs/.",
    )
    args = parser.parse_args()

    dados = coletar_estado_repositorio(raiz=args.caminho.resolve(), limite=args.limite)
    imprimir_resumo_terminal(dados)
    if not args.sem_salvar:
        caminho_json, caminho_md = salvar_logs(dados, raiz=args.caminho.resolve())
        print(f"Logs salvos em: {caminho_json.name} e {caminho_md.name} (versionamento/logs/)")


if __name__ == "__main__":
    main()
