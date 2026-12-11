"""Conta execuções planejadas por semana e compara com seu teto pessoal."""
import argparse
import json
from collections import Counter
from pathlib import Path

PESOS = ("baixo", "médio", "alto")


def inteiro_nao_negativo(valor, campo):
    if type(valor) is not int or valor < 0:
        raise ValueError(f"{campo} deve ser um inteiro não negativo")
    return valor


def pesar(dados):
    if not isinstance(dados, dict) or not isinstance(dados.get("rotinas"), list):
        raise ValueError("o JSON deve conter uma lista rotinas")
    teto = inteiro_nao_negativo(dados.get("teto_execucoes_semana"), "teto_execucoes_semana")
    contagem = Counter()
    nomes = set()
    for rotina in dados["rotinas"]:
        if not isinstance(rotina, dict):
            raise ValueError("cada rotina deve ser um objeto")
        nome = rotina.get("nome")
        if not isinstance(nome, str) or not nome.strip() or nome.strip().casefold() in nomes:
            raise ValueError("cada rotina precisa de um nome distinto")
        nomes.add(nome.strip().casefold())
        ativa = rotina.get("ativa", True)
        if not isinstance(ativa, bool):
            raise ValueError(f"{nome}: ativa deve ser true ou false")
        peso = rotina.get("peso")
        if peso not in PESOS:
            raise ValueError(f"{nome}: use peso baixo, médio ou alto")
        execucoes = inteiro_nao_negativo(rotina.get("vezes_por_semana"), f"{nome}: vezes_por_semana")
        if ativa:
            contagem[peso] += execucoes
    return contagem, teto


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", nargs="?", type=Path, default=Path("minhas-rotinas.json"))
    args = parser.parse_args()
    try:
        contagem, teto = pesar(json.loads(args.arquivo.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as erro:
        parser.exit(1, f"ERRO {erro}\n")

    total = sum(contagem.values())
    print(f"Execuções planejadas por semana: {total}")
    for peso in PESOS:
        print(f"Execuções de peso {peso}: {contagem[peso]}")
    print(f"Teto pessoal de execuções: {teto}")
    print(f"AVISO: {total - teto} acima do teto pessoal." if total > teto else "OK: dentro do teto pessoal.")
    print("Consulte Settings > Usage para verificar o consumo do plano.")


if __name__ == "__main__":
    main()
