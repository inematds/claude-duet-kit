"""Verifica o formato dos SKILL.md usados neste kit."""
import argparse
import re
from pathlib import Path

LIMITE_PALAVRAS = 800
SECOES = ("Entrada", "Passos", "Entregável", "Cuidados")
SECOES_POR_IDIOMA = {
    "pt": SECOES,
    "en": ("Input", "Steps", "Deliverable", "Safeguards"),
    "es": ("Entrada", "Pasos", "Entregable", "Cuidados"),
}


def checar(texto, idioma="pt"):
    frontmatter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", texto, re.S)
    yield "frontmatter delimitado", frontmatter is not None
    campos = {}
    if frontmatter:
        for linha in frontmatter[1].splitlines():
            chave, separador, valor = linha.partition(":")
            if separador and chave in ("name", "description"):
                campos.setdefault(chave, []).append(valor.strip().strip("\"'").strip())
    nomes = campos.get("name", [])
    descricoes = campos.get("description", [])
    yield "name único em kebab-case", (
        len(nomes) == 1 and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nomes[0]))
    )
    yield "description única e preenchida", len(descricoes) == 1 and bool(descricoes[0])

    corpo = texto[frontmatter.end():] if frontmatter else texto
    titulos = list(re.finditer(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", corpo, re.M))
    for secao in SECOES_POR_IDIOMA[idioma]:
        trechos = [
            corpo[titulo.end():titulos[i + 1].start() if i + 1 < len(titulos) else len(corpo)]
            for i, titulo in enumerate(titulos) if titulo[1].strip().casefold() == secao.casefold()
        ]
        yield f"seção {secao} preenchida", len(trechos) == 1 and bool(trechos[0].strip())
    palavras = len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b", corpo))
    yield f"tamanho ({palavras} palavras; teto do kit: {LIMITE_PALAVRAS})", 0 < palavras <= LIMITE_PALAVRAS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    parser.add_argument("--lang", choices=SECOES_POR_IDIOMA, default="pt")
    args = parser.parse_args()
    try:
        resultados = list(checar(args.arquivo.read_text(encoding="utf-8-sig"), args.lang))
    except (OSError, UnicodeError) as erro:
        print(f"ERRO {erro}")
        return 1
    for item, valido in resultados:
        print(f"{'OK' if valido else 'ERRO'} {item}")
    return 0 if all(valido for _, valido in resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
