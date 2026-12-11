"""Conta execuções planejadas por semana e compara com seu teto pessoal."""
import argparse
import json
from collections import Counter
from pathlib import Path

PESOS = ("baixo", "médio", "alto")
MENSAGENS = {
    "pt": {
        "erro": "ERRO",
        "lista": "o JSON deve conter uma lista rotinas",
        "objeto": "cada rotina deve ser um objeto",
        "nome": "cada rotina precisa de um nome distinto",
        "ativa": "{nome}: ativa deve ser true ou false",
        "peso": "{nome}: use peso baixo, médio ou alto",
        "inteiro": "{campo} deve ser um inteiro não negativo",
        "total": "Execuções planejadas por semana: {total}",
        "por_peso": "Execuções de peso {peso}: {quantidade}",
        "pesos": PESOS,
        "teto": "Teto pessoal de execuções: {teto}",
        "excesso": "AVISO: {excesso} acima do teto pessoal.",
        "ok": "OK: dentro do teto pessoal.",
        "uso": "Consulte Settings > Usage para verificar o consumo do plano.",
    },
    "en": {
        "erro": "ERROR",
        "lista": "the JSON must contain a rotinas list",
        "objeto": "each routine must be an object",
        "nome": "each routine needs a distinct name",
        "ativa": "{nome}: ativa must be true or false",
        "peso": "{nome}: use baixo, médio, or alto for peso",
        "inteiro": "{campo} must be a nonnegative integer",
        "total": "Planned runs per week: {total}",
        "por_peso": "{peso}-weight runs: {quantidade}",
        "pesos": ("Low", "Medium", "High"),
        "teto": "Personal run cap: {teto}",
        "excesso": "WARNING: {excesso} above the personal cap.",
        "ok": "OK: within the personal cap.",
        "uso": "Check Settings > Usage to see your plan usage.",
    },
    "es": {
        "erro": "ERROR",
        "lista": "el JSON debe contener una lista rotinas",
        "objeto": "cada rutina debe ser un objeto",
        "nome": "cada rutina necesita un nombre distinto",
        "ativa": "{nome}: ativa debe ser true o false",
        "peso": "{nome}: usa baixo, médio o alto en peso",
        "inteiro": "{campo} debe ser un entero no negativo",
        "total": "Ejecuciones planificadas por semana: {total}",
        "por_peso": "Ejecuciones de peso {peso}: {quantidade}",
        "pesos": ("bajo", "medio", "alto"),
        "teto": "Tope personal de ejecuciones: {teto}",
        "excesso": "AVISO: {excesso} por encima del tope personal.",
        "ok": "OK: dentro del tope personal.",
        "uso": "Consulta Settings > Usage para ver el consumo de tu plan.",
    },
}


def inteiro_nao_negativo(valor, campo, mensagens=MENSAGENS["pt"]):
    if type(valor) is not int or valor < 0:
        raise ValueError(mensagens["inteiro"].format(campo=campo))
    return valor


def pesar(dados, idioma="pt"):
    mensagens = MENSAGENS[idioma]
    if not isinstance(dados, dict) or not isinstance(dados.get("rotinas"), list):
        raise ValueError(mensagens["lista"])
    teto = inteiro_nao_negativo(dados.get("teto_execucoes_semana"), "teto_execucoes_semana", mensagens)
    contagem = Counter()
    nomes = set()
    for rotina in dados["rotinas"]:
        if not isinstance(rotina, dict):
            raise ValueError(mensagens["objeto"])
        nome = rotina.get("nome")
        if not isinstance(nome, str) or not nome.strip() or nome.strip().casefold() in nomes:
            raise ValueError(mensagens["nome"])
        nomes.add(nome.strip().casefold())
        ativa = rotina.get("ativa", True)
        if not isinstance(ativa, bool):
            raise ValueError(mensagens["ativa"].format(nome=nome))
        peso = rotina.get("peso")
        if peso not in PESOS:
            raise ValueError(mensagens["peso"].format(nome=nome))
        execucoes = inteiro_nao_negativo(
            rotina.get("vezes_por_semana"), f"{nome}: vezes_por_semana", mensagens
        )
        if ativa:
            contagem[peso] += execucoes
    return contagem, teto


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", nargs="?", type=Path, default=Path("minhas-rotinas.json"))
    parser.add_argument("--lang", choices=MENSAGENS, default="pt")
    args = parser.parse_args()
    mensagens = MENSAGENS[args.lang]
    try:
        contagem, teto = pesar(json.loads(args.arquivo.read_text(encoding="utf-8-sig")), args.lang)
    except (OSError, ValueError) as erro:
        parser.exit(1, f"{mensagens['erro']} {erro}\n")

    total = sum(contagem.values())
    print(mensagens["total"].format(total=total))
    for peso, rotulo in zip(PESOS, mensagens["pesos"]):
        print(mensagens["por_peso"].format(peso=rotulo, quantidade=contagem[peso]))
    print(mensagens["teto"].format(teto=teto))
    print(mensagens["excesso"].format(excesso=total - teto) if total > teto else mensagens["ok"])
    print(mensagens["uso"])


if __name__ == "__main__":
    main()
