import subprocess
import sys
import unittest
from pathlib import Path

from ferramentas.checar_skill import LIMITE_PALAVRAS, checar
from ferramentas.montar_regras import montar
from ferramentas.pesar_rotinas import pesar

RAIZ = Path(__file__).resolve().parents[1]


def rodar(script, arquivo, *opcoes):
    return subprocess.run(
        [sys.executable, "ferramentas/" + script, arquivo, *opcoes],
        cwd=RAIZ, capture_output=True, text=True, check=False,
    )


class TestSkill(unittest.TestCase):
    def test_modelo_e_tres_exemplos(self):
        for idioma, raiz in (("pt", RAIZ), ("en", RAIZ / "en"), ("es", RAIZ / "es")):
            arquivos = sorted((raiz / "skills").glob("*/SKILL.md"))
            self.assertEqual(len(arquivos), 3)
            for arquivo in [raiz / "skills/MODELO-SKILL.md", *arquivos]:
                with self.subTest(arquivo=arquivo):
                    self.assertTrue(all(ok for _, ok in checar(arquivo.read_text(encoding="utf-8"), idioma)))
            retorno = rodar("checar_skill.py", str(arquivos[0]), "--lang", idioma)
            self.assertEqual(retorno.returncode, 0, retorno.stdout)

    def test_duplicata_secao_vazia_e_teto(self):
        base = "---\nname: uma\nname: outra\ndescription: Exemplo\n---\n## Entrada\n\n"
        texto = base + "## Passos\n" + "palavra " * LIMITE_PALAVRAS
        falhas = [item for item, ok in checar(texto) if not ok]
        self.assertIn("name único em kebab-case", falhas)
        self.assertIn("seção Entrada preenchida", falhas)
        self.assertTrue(any(item.startswith("tamanho") for item in falhas))

    def test_arquivo_ausente(self):
        retorno = rodar("checar_skill.py", "ausente.md")
        self.assertEqual(retorno.returncode, 1)
        self.assertIn("ERRO", retorno.stdout)

    def test_saida_da_skill_localizada(self):
        for idioma, trecho in (("en", "Input section is filled in"), ("es", "sección Pasos completa")):
            with self.subTest(idioma=idioma):
                arquivo = f"{idioma}/skills/promessas-da-semana/SKILL.md"
                retorno = rodar("checar_skill.py", arquivo, "--lang", idioma)
                self.assertEqual(retorno.returncode, 0, retorno.stderr)
                self.assertIn(trecho, retorno.stdout)


class TestRegras(unittest.TestCase):
    def test_exemplo_cli(self):
        retorno = rodar("montar_regras.py", "exemplos/minhas-regras.json")
        self.assertEqual(retorno.returncode, 0)
        for parte in ("rascunho", "18:00 às 09:00", "fim de semana", "Nunca pague"):
            self.assertIn(parte, retorno.stdout)

    def test_exemplos_localizados_com_fuso_a_preencher(self):
        exemplos = {
            "en": ("Start with a draft", "[your time zone]", "Organize authorized references"),
            "es": ("Empieza con un borrador", "[tu zona horaria]", "Organizar las referencias autorizadas"),
        }
        for idioma, trechos in exemplos.items():
            with self.subTest(idioma=idioma):
                arquivo = f"{idioma}/exemplos/minhas-regras.json"
                retorno = rodar("montar_regras.py", arquivo, "--lang", idioma)
                self.assertEqual(retorno.returncode, 0, retorno.stderr)
                for trecho in trechos:
                    self.assertIn(trecho, retorno.stdout)
                self.assertNotIn("America/Sao_Paulo", retorno.stdout)

    def test_rejeita_horario_e_multilinha(self):
        dados = {"horario_local": "São Paulo", "silencio_de": "18:00", "silencio_ate": "08:59"}
        with self.assertRaisesRegex(ValueError, "09:00"):
            montar(dados)
        dados.update(silencio_ate="09:00", pode_sozinho=["ação\nlinha"])
        with self.assertRaisesRegex(ValueError, "uma linha"):
            montar(dados)


class TestRotinas(unittest.TestCase):
    def test_cli_aponta_excesso_e_exclui_pausadas(self):
        retorno = rodar("pesar_rotinas.py", "exemplos/minhas-rotinas.json")
        self.assertEqual(retorno.returncode, 0)
        self.assertIn("semana: 7", retorno.stdout)
        self.assertIn("Execuções de peso médio: 1", retorno.stdout)
        self.assertIn("Execuções de peso alto: 5", retorno.stdout)
        self.assertIn("AVISO: 1 acima", retorno.stdout)

    def test_contagem_e_aviso_localizados(self):
        exemplos = {
            "en": ("Planned runs per week: 7", "High-weight runs: 5", "WARNING: 1 above"),
            "es": ("Ejecuciones planificadas por semana: 7", "Ejecuciones de peso alto: 5", "AVISO: 1 por encima"),
        }
        for idioma, trechos in exemplos.items():
            with self.subTest(idioma=idioma):
                arquivo = f"{idioma}/exemplos/minhas-rotinas.json"
                retorno = rodar("pesar_rotinas.py", arquivo, "--lang", idioma)
                self.assertEqual(retorno.returncode, 0, retorno.stderr)
                for trecho in trechos:
                    self.assertIn(trecho, retorno.stdout)

    def test_teto_zero_sem_rotinas(self):
        contagem, teto = pesar({"teto_execucoes_semana": 0, "rotinas": []})
        self.assertEqual(sum(contagem.values()), teto)

    def test_rejeita_booleano_como_contagem_e_nome_repetido(self):
        with self.assertRaises(ValueError):
            pesar({"teto_execucoes_semana": True, "rotinas": []})
        rotina = {"nome": "Agenda", "vezes_por_semana": 1, "peso": "médio"}
        with self.assertRaisesRegex(ValueError, "distinto"):
            pesar({"teto_execucoes_semana": 5, "rotinas": [rotina, rotina]})
