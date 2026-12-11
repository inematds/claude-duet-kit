"""Gera regras para colar no Duet a partir de um arquivo JSON local."""
import argparse
import json
import re
from pathlib import Path


MENSAGENS = {
    "pt": {
        "erro": "ERRO",
        "objeto": "o JSON deve conter um objeto de regras",
        "linha": "{campo} deve conter uma linha de texto",
        "hora": "{campo} deve usar HH:MM no formato de 24 horas",
        "intervalo": "o silêncio deve atravessar a meia-noite e terminar às 09:00 ou depois",
        "lista": "pode_sozinho deve ser uma lista",
        "regras": (
            "Comece com um rascunho e indique a fonte para minha revisão.",
            "Nunca pague, envie mensagens, assine ou apague sem minha aprovação para a ação específica.",
            "Use meu horário local ({horario}). Mantenha silêncio das {inicio} às {fim}.",
            "Nada antes das 9h. Deixe o fim de semana em silêncio salvo autorização expressa para uma ocasião.",
            "As aprovações acima prevalecem. Só prossiga sozinho se o erro for barato e desfazível.",
        ),
        "permitidas": "Ações de baixo risco no meu escopo:",
        "duvida": "Se houver dúvida, peça minha decisão. Mantenha senhas e dados sensíveis fora do chat.",
    },
    "en": {
        "erro": "ERROR",
        "objeto": "the JSON must contain a rules object",
        "linha": "{campo} must contain one line of text",
        "hora": "{campo} must use 24-hour HH:MM format",
        "intervalo": "quiet hours must cross midnight and end at 09:00 or later",
        "lista": "pode_sozinho must be a list",
        "regras": (
            "Start with a draft and cite the source for my review.",
            "Ask for my approval for each specific payment, message, signature, or deletion before proceeding.",
            "Use my local time ({horario}). Stay quiet from {inicio} until {fim}.",
            "Start at 09:00 or later. Stay quiet on weekends unless I approve a specific exception.",
            "Follow the approval rules above. Proceed on your own only if mistakes are low-cost and reversible.",
        ),
        "permitidas": "Low-risk actions within my scope:",
        "duvida": "If in doubt, ask me to decide. Keep passwords and sensitive data out of the chat.",
    },
    "es": {
        "erro": "ERROR",
        "objeto": "el JSON debe contener un objeto de reglas",
        "linha": "{campo} debe contener una línea de texto",
        "hora": "{campo} debe usar el formato HH:MM de 24 horas",
        "intervalo": "el silencio debe cruzar la medianoche y terminar a las 09:00 o después",
        "lista": "pode_sozinho debe ser una lista",
        "regras": (
            "Empieza con un borrador e indica la fuente para que yo la revise.",
            "Pídeme aprobación antes de cada pago, envío de mensajes, firma o eliminación.",
            "Usa mi hora local ({horario}). Mantén el silencio desde las {inicio} hasta las {fim}.",
            "Empieza a las 09:00 o después. Mantén el silencio los fines de semana salvo que apruebe una excepción concreta.",
            "Respeta las reglas de aprobación anteriores. Actúa por tu cuenta solo si el error es de bajo costo y se puede revertir.",
        ),
        "permitidas": "Acciones de bajo riesgo dentro de mi alcance:",
        "duvida": "Si tienes dudas, pídeme que decida. Mantén las contraseñas y los datos sensibles fuera del chat.",
    },
}


def texto_unico(valor, campo, mensagens=MENSAGENS["pt"]):
    if not isinstance(valor, str) or not valor.strip() or len(valor.splitlines()) != 1:
        raise ValueError(mensagens["linha"].format(campo=campo))
    return valor.strip()


def montar(dados, idioma="pt"):
    mensagens = MENSAGENS[idioma]
    if not isinstance(dados, dict):
        raise ValueError(mensagens["objeto"])
    horario = texto_unico(dados.get("horario_local"), "horario_local", mensagens)
    inicio = dados.get("silencio_de")
    fim = dados.get("silencio_ate")
    for campo, hora in (("silencio_de", inicio), ("silencio_ate", fim)):
        if not isinstance(hora, str) or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", hora):
            raise ValueError(mensagens["hora"].format(campo=campo))
    if inicio == fim or fim < "09:00" or inicio <= fim:
        raise ValueError(mensagens["intervalo"])

    pode_sozinho = dados.get("pode_sozinho", [])
    if not isinstance(pode_sozinho, list):
        raise ValueError(mensagens["lista"])
    permitidas = [texto_unico(acao, "pode_sozinho", mensagens) for acao in pode_sozinho]
    regras = [
        regra.format(horario=horario, inicio=inicio, fim=fim)
        for regra in mensagens["regras"]
    ]
    if permitidas:
        regras += [mensagens["permitidas"]] + [f"  - {acao}" for acao in permitidas]
    regras.append(mensagens["duvida"])
    return "\n".join(f"- {linha}" if not linha.startswith("  ") else linha for linha in regras)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", nargs="?", type=Path, default=Path("minhas-regras.json"))
    parser.add_argument("--lang", choices=MENSAGENS, default="pt")
    args = parser.parse_args()
    try:
        print(montar(json.loads(args.arquivo.read_text(encoding="utf-8-sig")), args.lang))
    except (OSError, ValueError) as erro:
        parser.exit(1, f"{MENSAGENS[args.lang]['erro']} {erro}\n")


if __name__ == "__main__":
    main()
