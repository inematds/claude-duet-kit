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
MENSAGENS = {
    "pt": (
        "frontmatter delimitado",
        "name único em kebab-case",
        "description única e preenchida",
        "seção {secao} preenchida",
        "tamanho ({palavras} palavras; teto do kit: {limite})",
        "ERRO",
    ),
    "en": (
        "frontmatter has delimiters",
        "name is unique and uses kebab-case",
        "description is unique and filled in",
        "{secao} section is filled in",
        "length ({palavras} words, kit cap: {limite})",
        "ERROR",
    ),
    "es": (
        "frontmatter delimitado",
        "name único en kebab-case",
        "description única y completa",
        "sección {secao} completa",
        "longitud ({palavras} palabras, tope del kit: {limite})",
        "ERROR",
    ),
}


def checar(texto, idioma="pt"):
    rot_frontmatter, rot_nome, rot_descricao, rot_secao, rot_tamanho, _ = MENSAGENS[idioma]
    frontmatter = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", texto, re.S)
    yield rot_frontmatter, frontmatter is not None
    campos = {}
    if frontmatter:
        for linha in frontmatter[1].splitlines():
            chave, separador, valor = linha.partition(":")
            if separador and chave in ("name", "description"):
                campos.setdefault(chave, []).append(valor.strip().strip("\"'").strip())
    nomes = campos.get("name", [])
    descricoes = campos.get("description", [])
    yield rot_nome, (
        len(nomes) == 1 and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nomes[0]))
    )
    yield rot_descricao, len(descricoes) == 1 and bool(descricoes[0])

    corpo = texto[frontmatter.end():] if frontmatter else texto
    titulos = list(re.finditer(r"^#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", corpo, re.M))
    for secao in SECOES_POR_IDIOMA[idioma]:
        trechos = [
            corpo[titulo.end():titulos[i + 1].start() if i + 1 < len(titulos) else len(corpo)]
            for i, titulo in enumerate(titulos) if titulo[1].strip().casefold() == secao.casefold()
        ]
        yield rot_secao.format(secao=secao), len(trechos) == 1 and bool(trechos[0].strip())
    palavras = len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b", corpo))
    yield rot_tamanho.format(palavras=palavras, limite=LIMITE_PALAVRAS), 0 < palavras <= LIMITE_PALAVRAS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    parser.add_argument("--lang", choices=SECOES_POR_IDIOMA, default="pt")
    args = parser.parse_args()
    rot_erro = MENSAGENS[args.lang][-1]
    try:
        resultados = list(checar(args.arquivo.read_text(encoding="utf-8-sig"), args.lang))
    except (OSError, UnicodeError) as erro:
        print(f"{rot_erro} {erro}")
        return 1
    for item, valido in resultados:
        print(f"{'OK' if valido else rot_erro} {item}")
    return 0 if all(valido for _, valido in resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
