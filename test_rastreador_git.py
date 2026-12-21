"""Testes automatizados para rastreador_git.py sem alterar o repositorio principal."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from rastreador_git import (
    coletar_estado_repositorio,
    formatar_relatorio_markdown,
    identificar_papel,
    salvar_logs,
)


class RastreadorGitTest(unittest.TestCase):
    def test_identificar_papeis_equipe(self):
        self.assertIn("Usuario A", identificar_papel("luizoryone@gmail.com"))
        self.assertIn("Usuario B", identificar_papel("emirados2000@hotmail.com"))
        self.assertEqual(identificar_papel("terceiro@exemplo.com"), "Outro colaborador")

    def test_diretorio_sem_git_nao_falha(self):
        with tempfile.TemporaryDirectory() as tmp:
            dados = coletar_estado_repositorio(Path(tmp))
            self.assertFalse(dados["inicializado"])
            self.assertIsNone(dados["branch_atual"])
            self.assertIn("git init", dados["mensagem"])
            md = formatar_relatorio_markdown(dados)
            self.assertIn("Nao", md)

    def test_rastreamento_completo_duas_contas_e_feature_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)

            def git(*args):
                res = subprocess.run(
                    ["git", *args],
                    cwd=str(repo),
                    capture_output=True,
                    text=True,
                    check=True,
                )
                return res.stdout

            git("init", "-b", "main")
            git("config", "user.name", "Luiz Mantenedor")
            git("config", "user.email", "luizoryone@gmail.com")
            (repo / "base.txt").write_text("versao inicial\n", encoding="utf-8")
            git("add", "base.txt")
            git("commit", "-m", "feat: cria base inicial do GasLab")

            # Simula trabalho remoto da segunda conta em uma feature branch
            git("checkout", "-b", "feat/frontend-consumo-zero")
            git("config", "user.name", "Luiz Colaborador Edge")
            git("config", "user.email", "emirados2000@hotmail.com")
            (repo / "frontend_nota.txt").write_text("preset consumo zero\n", encoding="utf-8")
            git("add", "frontend_nota.txt")
            git("commit", "-m", "feat(frontend): adiciona preset consumo zero")

            # Arquivo em andamento ainda nao comitado
            (repo / "rascunho_em_progresso.txt").write_text("wip\n", encoding="utf-8")

            dados = coletar_estado_repositorio(repo, limite=10)
            self.assertTrue(dados["inicializado"])
            self.assertEqual(dados["branch_atual"], "feat/frontend-consumo-zero")
            self.assertIn("main", dados["branches"])
            self.assertIn("feat/frontend-consumo-zero", dados["branches"])
            self.assertEqual(dados["em_andamento"]["nao_rastreados"], ["rascunho_em_progresso.txt"])
            self.assertEqual(len(dados["commits_exclusivos_da_branch"]), 1)
            self.assertEqual(dados["commits_exclusivos_da_branch"][0]["email"], "emirados2000@hotmail.com")
            self.assertEqual(len(dados["historico_concluido"]), 2)
            self.assertEqual(dados["resumo_colaboradores"]["luizoryone@gmail.com"]["total_commits"], 1)
            self.assertEqual(dados["resumo_colaboradores"]["emirados2000@hotmail.com"]["total_commits"], 1)

            caminho_json, caminho_md = salvar_logs(dados, repo)
            self.assertTrue(caminho_json.is_file())
            self.assertTrue(caminho_md.is_file())
            carregado = json.loads(caminho_json.read_text(encoding="utf-8"))
            self.assertEqual(carregado["branch_atual"], "feat/frontend-consumo-zero")
            self.assertIn("emirados2000@hotmail.com", caminho_md.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
