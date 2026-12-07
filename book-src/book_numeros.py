# -*- coding: utf-8 -*-
"""Numeros usados no texto do livro. Tudo sai de numeros_2025.json / numeros_2024.json
(dados_go.py) ou de current_data.json (montar_data.py): nada e digitado no texto."""
import json
from pathlib import Path

from formato import n, d, sinal, nome_ies  # noqa: F401  (reexportados para o texto)

AQUI = Path(__file__).resolve().parent
_ler = lambda f: json.load(open(AQUI / f, encoding="utf-8"))

N, N24, DATA = _ler("numeros_2025.json"), _ler("numeros_2024.json"), _ler("current_data.json")
G, BR, U, R = N["goias"], N["brasil"], N["ufs"], N["ranking"]
G24, BR24 = N24["goias"], N24["brasil"]
UGO = U["GO"]
IDX = {x["id"]: x for x in DATA["indices"]}

CNES, INSCRITOS = 3408, 14000                 # CNES mai/2026; CRF-GO 2024
POP_IBGE_2022 = 7056495

VT = G["vagas_total"]
VP, VS = G["vagas"]["presencial"], G["vagas"]["semipresencial"]
P = lambda a, b: d(a / b * 100)
PRIV = VT - G["publico_vagas"]
SEM = d(G["pct_vagas_sem_avaliacao"])
DES = G["desertos_ativos"]
DES_FP = d(G["desertos_ativos_com_fp"] / DES * 100, 0)
SO_POLO = G["municipios_so_polo_ativo"]
RAZAO_CNES = d(VT / CNES)
MM = G["matriculas_por_modalidade"]
TOP = N["ranking_ies"]
SOMA15 = sum(x["vagas"] for x in TOP[:15])
REG = DATA["regioes_saude"]["por_regiao"]
TOP5_MUN = N["top_municipios"][1:6]
SOMA5_MUN = sum(v for _, v in TOP5_MUN)
UF_NOME = {"MS": "Mato Grosso do Sul", "DF": "Distrito Federal", "RO": "Rondônia", "AC": "Acre",
           "RJ": "Rio de Janeiro", "PR": "Paraná", "PE": "Pernambuco", "SP": "São Paulo",
           "CE": "Ceará", "SC": "Santa Catarina", "AM": "Amazonas", "RR": "Roraima", "AP": "Amapá",
           "MT": "Mato Grosso", "GO": "Goiás", "PA": "Pará", "TO": "Tocantins", "MA": "Maranhão",
           "ES": "Espírito Santo", "BA": "Bahia", "PB": "Paraíba", "PI": "Piauí", "SE": "Sergipe",
           "AL": "Alagoas", "MG": "Minas Gerais", "RN": "Rio Grande do Norte", "RS": "Rio Grande do Sul"}
POLOS_DECL = G["municipios_ativos_polos_declarados"]
DEF_POLO = ("Polo é o local de oferta com registro na tabela de alunos do Censo. Contando todos os locais "
            f"declarados pelas instituições, com ou sem aluno, os municípios com oferta ativa em Goiás seriam "
            f"{POLOS_DECL}, e não {G['municipios_ativos']}.")
EXTRACAO = "microdados publicados pelo INEP em 26/11/2026, processados em 07/12/2026"
DATA_EDICAO = "07/12/2026"

# Frases interpretativas que so valem se os numeros disserem o que elas dizem.
assert G["densidade"] > BR["densidade"] and G["densidade"] > BR["densidade_media_uf"]
assert UGO["CC"] < BR["CC"] and UGO["IDD"] < BR["IDD"] and UGO["CPC"] < BR["CPC"]
assert G["vagas"]["ead"] == 0 and BR["vagas_ead"] == 0
assert G["goiania_pct"] > 50
assert UGO["ICT"] > R["ICT"]["mediana"] and UGO["IAF"] < R["IAF"]["mediana"] and UGO["ICON"] < R["ICON"]["mediana"]
assert VT < G24["vagas_total"]
assert REG["Nordeste II"]["municipios_oferta"] == 0
assert all(REG[r]["vagas"] == 0 for r in ("Nordeste I", "Nordeste II", "Rio Vermelho", "São Patrício II"))
