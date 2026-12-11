"""Gera regras para colar no Duet a partir de um arquivo JSON local."""
import argparse
import json
import re
from pathlib import Path


def texto_unico(valor, campo):
    if not isinstance(valor, str) or not valor.strip() or len(valor.splitlines()) != 1:
        raise ValueError(f"{campo} deve conter uma linha de texto")
    return valor.strip()


def montar(dados):
    if not isinstance(dados, dict):
        raise ValueError("o JSON deve conter um objeto de regras")
    horario = texto_unico(dados.get("horario_local"), "horario_local")
    inicio = dados.get("silencio_de")
    fim = dados.get("silencio_ate")
    for campo, hora in (("silencio_de", inicio), ("silencio_ate", fim)):
        if not isinstance(hora, str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", hora):
            raise ValueError(f"{campo} deve usar HH:MM no formato de 24 horas")
    if inicio == fim or fim < "09:00" or inicio <= fim:
        raise ValueError("o silêncio deve atravessar a meia-noite e terminar às 09:00 ou depois")

    pode_sozinho = dados.get("pode_sozinho", [])
    if not isinstance(pode_sozinho, list):
        raise ValueError("pode_sozinho deve ser uma lista")
    permitidas = [texto_unico(acao, "pode_sozinho") for acao in pode_sozinho]
    regras = [
        "Comece com um rascunho e indique a fonte para minha revisão.",
        "Nunca pague, envie mensagens, assine ou apague sem minha aprovação para a ação específica.",
        f"Use meu horário local ({horario}). Mantenha silêncio das {inicio} às {fim}.",
        "Nada antes das 9h. Deixe o fim de semana em silêncio salvo autorização expressa para uma ocasião.",
        "As aprovações acima prevalecem. Só prossiga sozinho se o erro for barato e desfazível.",
    ]
    if permitidas:
        regras += ["Ações de baixo risco no meu escopo:"] + [f"  - {acao}" for acao in permitidas]
    regras += ["Se houver dúvida, peça minha decisão. Mantenha senhas e dados sensíveis fora do chat."]
    return "\n".join(f"- {linha}" if not linha.startswith("  ") else linha for linha in regras)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", nargs="?", type=Path, default=Path("minhas-regras.json"))
    args = parser.parse_args()
    try:
        print(montar(json.loads(args.arquivo.read_text(encoding="utf-8-sig"))))
    except (OSError, ValueError) as erro:
        parser.exit(1, f"ERRO {erro}\n")


if __name__ == "__main__":
    main()
