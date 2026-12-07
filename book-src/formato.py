# -*- coding: utf-8 -*-
"""Numeros no formato brasileiro e nomes de instituicao legiveis."""


def n(v):
    """8161 -> '8.161'"""
    return f"{v:,}".replace(",", ".")


def d(v, casas=1):
    """26.2 -> '26,2'"""
    return f"{v:.{casas}f}".replace(".", ",")


def sinal(v, casas=1):
    return ("+" if v > 0 else "−" if v < 0 else "") + d(abs(v), casas)


_PARTICULAS = {"De": "de", "Da": "da", "Do": "do", "Das": "das", "Dos": "dos", "E": "e"}


def nome_ies(s):
    """O INEP mistura CAIXA ALTA e Iniciais; padroniza so a caixa, nunca a grafia."""
    if s == s.upper():
        s = s.title()
    palavras = s.split()
    return " ".join([palavras[0]] + [_PARTICULAS.get(p, p) for p in palavras[1:]])
