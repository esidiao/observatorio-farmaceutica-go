# -*- coding: utf-8 -*-
"""
Monta current_data.json (o objeto DATA do painel e a base dos graficos) da edicao
Censo 2025: numeros de numeros_2025.json; o que nao vem do Censo e herdado da
edicao de julho/2026 com o ano de origem declarado.

Uso (de dentro de book-src/):  python montar_data.py
"""
import copy
import json
from pathlib import Path

from formato import n, d, nome_ies

AQUI = Path(__file__).resolve().parent
ANTES = json.load(open(AQUI.parent / "edicoes/censo-2024/book-src/current_data.json", encoding="utf-8"))
N = json.load(open(AQUI / "numeros_2025.json", encoding="utf-8"))
G, BR, U, R = N["goias"], N["brasil"], N["ufs"], N["ranking"]
UGO = U["GO"]

EDICAO = "Edição Censo 2025"
EXTRACAO = "microdados publicados pelo INEP em 26/11/2026, processados em 07/12/2026"
CENSO = "Censo INEP 2025"
CENSO_POP = f"Censo INEP 2025/IBGE {G['pop_ano']}"
CNES_ATIVOS, INSCRITOS = 3408, 14000          # CNES mai/2026; CRF-GO 2024

vt = G["vagas_total"]
vp, vs = G["vagas"]["presencial"], G["vagas"]["semipresencial"]
pct = lambda a, b: round(a / b * 100, 1)
priv = vt - G["publico_vagas"]
pct_priv = pct(priv, vt)
pct_pub = pct(G["publico_vagas"], vt)
desert_fp = round(G["desertos_ativos_com_fp"] / G["desertos_ativos"], 3)

D = copy.deepcopy(ANTES)

D["meta"].update({
    "edicao": f"{EDICAO} — {EXTRACAO}",
    "fonte_base": f"Censo da Educação Superior 2025 (INEP/MEC; {EXTRACAO}); ENADE/CPC 2023 (INEP/MEC); "
                  f"IBGE estimativa {G['pop_ano']}; CNES (mai/2026); Programa Farmácia Popular (out/2026); "
                  "Observatório Nacional da Formação Farmacêutica",
    "atualizacao": "Vagas, cursos, instituições, municípios e polos contam só a oferta em atividade; a que está "
                   "em extinção é informada à parte. Polo é o local de oferta com registro de aluno no Censo. "
                   "Vagas de 2024 e de 2025 não são comparáveis.",
})


def kpi(k, v, suf, fonte):
    return {"k": k, "v": v, "suf": suf, "t": "observado", "fonte": fonte}


D["kpis"] = [
    kpi("IES com oferta ativa de Farmácia", G["ies_ativas"], "", CENSO),
    kpi("Vagas anuais em cursos ativos", vt, "", CENSO),
    kpi("Concentração em Goiânia (oferta presencial)", G["goiania_pct"], "%", CENSO),
    kpi("Municípios sem oferta ativa (desertos)", G["desertos_ativos"], "/246", f"{CENSO}/IBGE"),
    kpi("Vagas em cursos sem resultado no ENADE 2023", G["pct_vagas_sem_avaliacao"], "%", f"{CENSO} + ENADE 2023"),
    kpi("Farmacêuticos em atividade", CNES_ATIVOS, "", "CNES mai/2026"),
    kpi("Densidade de vagas", G["densidade"], "/100 mil hab.", CENSO_POP),
    kpi("Dependência da rede privada", pct_priv, "%", CENSO),
]

D["modalidade_vagas"] = {"labels": ["Presencial", "Semipresencial"], "valores": [vp, vs], "t": "observado",
                         "fonte": f"{CENSO} — cursos em atividade. EaD: nenhum curso ativo; "
                                  f"{n(G['vagas_em_extincao'])} vagas declaradas em cursos em extinção"}
D["cursos_modalidade"] = {"labels": ["Presencial", "Semipresencial"],
                          "valores": [G["cursos"]["presencial"], G["cursos"]["semipresencial"]],
                          "t": "observado", "fonte": f"{CENSO} — cursos em atividade em Goiás"}
so_polo = G["municipios_so_polo_ativo"]
D["cobertura_municipal"] = {
    "labels": ["Com curso presencial", "Só polo semipresencial", "Só oferta em extinção", "Sem registro"],
    "valores": [G["municipios_presencial"], so_polo, G["municipios_so_extincao"], G["desertos_registro"]],
    "t": "observado", "fonte": f"{CENSO}/IBGE — 246 municípios"}
D["setor"] = {"labels": ["Privado", "Público"], "valores": [priv, G["publico_vagas"]], "t": "observado",
              "fonte": f"{CENSO} ({d(pct_pub)}% das vagas ativas em rede pública)"}
D["vagas_municipio"] = {
    "labels": [a for a, _ in N["top_municipios"]], "valores": [b for _, b in N["top_municipios"]],
    "t": "observado", "fonte": f"{CENSO} — 8 municípios com mais vagas presenciais",
    "nota": f"As {n(vs)} vagas semipresenciais são atribuídas à sede da instituição e não entram no recorte municipal."}
D["qualidade"]["fonte"] = (f"INEP/ENADE e CPC 2023 (sem ciclo novo). IDD sobre {G['cursos_idd']} cursos de Goiás; "
                           "Brasil: média ponderada pelos concluintes participantes.")

ordem = sorted(U, key=lambda u: -U[u]["vagas_por_100k"])
D["densidade_uf"] = {"labels": ordem, "valores": [U[u]["vagas_por_100k"] for u in ordem], "media": BR["densidade"],
                     "go_z": G["densidade_z"], "t": "observado",
                     "fonte": f"{CENSO_POP} — vagas ativas por 100 mil hab. (capacidade sediada)"}
D["densidade_go_br"] = {"labels": ["Goiás", "Brasil"], "valores": [G["densidade"], BR["densidade"]],
                        "t": "observado", "fonte": CENSO_POP}
D["centro_oeste"] = {"labels": ["Centro-Oeste", "Brasil", "Sudeste"],
                     "valores": [N["regioes_densidade"]["Centro-Oeste"], BR["densidade"],
                                 N["regioes_densidade"]["Sudeste"]],
                     "t": "observado", "fonte": f"{CENSO_POP} — vagas ativas/100 mil hab. (agregado de cada região)"}
D["avaliacao"] = {"labels": ["Sem resultado no ENADE 2023", "Com resultado"],
                  "valores": [G["vagas_sem_avaliacao"], G["vagas_avaliadas"]], "t": "observado",
                  "fonte": f"{CENSO} + ENADE 2023: vagas de 2025 conforme o curso tenha ou não resultado "
                           f"no ENADE 2023 ({n(G['vagas_avaliadas'])} de {n(vt)} vagas)"}
D["concentracao"] = {"hhi": round(G["HHI"] * 10000), "hhi_mantenedora": round(G["HHI_mantenedora"] * 10000),
                     "cr2": round(G["CR2"] * 100, 1), "cr10": round(G["CR10"] * 100, 1),
                     "goiania": G["goiania_pct"], "t": "observado",
                     "fonte": f"{CENSO} — HHI/CR2/CR10 por IES sobre vagas presenciais ativas (HHI em 0–10.000)"}

D["serie"]["fonte"] = "CRF-GO (2020, 2024); projeção ~7,5%/ano. Não vem do Censo; sem atualização nesta edição."
D["situacao"]["fonte"] = ("e-MEC jun/2026 (101 registros) — situação cadastral de registro e-MEC, não recalculada "
                          "nesta edição; a situação medida pelo Censo 2025 aparece nos demais gráficos")

g_cpc = "CPC/ENADE 2023"
D["docente"]["fonte"] = f"{g_cpc} — corpo docente dos cursos avaliados ({G['cursos_cpc']} cursos)"
p = G["perfil"]
D["perfil_discente"] = {
    "labels": ["Mulheres (ingressantes)", "Pretos, pardos ou indígenas", "FIES/PROUNI (ingressantes)",
               "Vagas no noturno"],
    "valores": [p["pct_mulheres"], p["pct_ppi"], p["pct_financiamento"], p["pct_noturno"]], "t": "observado",
    "fonte": f"{CENSO}. Recorte divulgado para {d(p['cobertura_sexo'])}% dos ingressantes (sexo) e "
             f"{d(p['cobertura_cor'])}% (cor/raça e financiamento): o INEP suprime os polos, e esses "
             "percentuais retratam sobretudo o presencial"}
D["ead_polos"] = {"municipios": G["polos_ativos_municipios"], "registros": G["polos_ativos"],
                  "municipios_extincao": G["polos_extincao_municipios"], "registros_extincao": G["polos_extincao"],
                  "t": "observado", "fonte": f"{CENSO} — polos: ativos são semipresenciais; os de EaD estão em extinção"}

D["ranking_ies"] = [{"nome": nome_ies(x["nome"]), "vagas": x["vagas"], "categoria": x["categoria"]}
                    for x in N["ranking_ies"][:15]]
D["ranking_ies_fonte"] = f"{CENSO} — vagas presenciais ativas em Goiás, por instituição"
D["municipios_detalhe"] = dict(sorted(N["municipios"].items(), key=lambda kv: kv[1]["nome"]))
D["municipios_detalhe_fonte"] = (f"{CENSO} — microdado por município ({EXTRACAO}). Vagas, cursos e IES: só em "
                                 "atividade; matrículas, ingressos e concluintes: todos")

# regioes de saude (a malha SES-GO nao muda; os numeros sim)
mr = D["municipio_regiao"]
for nome, r in D["regioes_saude"]["por_regiao"].items():
    muns = [m for c, m in N["municipios"].items() if mr[c]["regiao"] == nome]
    ativos = [m for m in muns if m["ativo"]]
    r.update({"municipios_oferta": len(ativos), "municipios_presencial": sum(m["presencial"] for m in muns),
              "municipios_so_extincao": len(muns) - len(ativos), "vagas": sum(m["vagas"] for m in muns),
              "cursos": sum(m["n_cursos"] for m in muns), "matriculas": sum(m["matriculas"] for m in muns)})
D["regioes_saude"]["fonte"] = (f"{CENSO} cruzado com o Plano Diretor de Regionalização da SES-GO "
                               "(18 regiões de saúde, consultado em 09/07/2026)")
assert sum(r["vagas"] for r in D["regioes_saude"]["por_regiao"].values()) == vp
assert sum(r["municipios_oferta"] for r in D["regioes_saude"]["por_regiao"].values()) == G["municipios_ativos"]

D["farmacia_popular"] = {"municipios": G["municipios_fp"], "t": "observado",
                         "fonte": "Programa Farmácia Popular via Observatório Nacional, competência out/2026"}
D["contexto"].update({"pop": G["populacao"], "oferta_municipios": G["municipios_ativos"],
                      "desertos": G["desertos_ativos"], "matriculas_total": G["matriculas"],
                      "concluintes_total": G["concluintes"], "taxa_retencao": G["pct_taxa_conclusao"]})

# ── indices ───────────────────────────────────────────────────────────────────
antigos = {x["id"]: x for x in ANTES["indices"]}


def indice(i, **kw):
    x = copy.deepcopy(antigos[i])
    x.pop("fonte_atualizada", None)
    x.update(kw)
    return x


iir = G["municipios_ativos"] / 246
iva = G["pct_vagas_sem_avaliacao"] / 100
pos = lambda k: f"{R[k]['posicao']}ª posição (de {R[k]['n']} UFs)"
D["indices"] = [
    indice("ict", valor=round(UGO["ICT"], 3), valor_txt=d(UGO["ICT"], 3),
           formula="ICT = ½ × (vagas na capital ÷ vagas presenciais) + ½ × (1 − municípios com oferta ativa ÷ 246).",
           interp=f"Goiás ocupa a {pos('ICT')}. Goiânia concentra {d(G['goiania_pct'])}% das vagas presenciais.",
           faixas=f"Mediana nacional: {d(R['ICT']['mediana'], 3)} · Goiás: {R['ICT']['posicao']}º de 27 UFs",
           limitacoes=f"Conta só os {G['municipios_ativos']} municípios com oferta ativa. O Observatório Nacional "
                      f"publica {d(UGO['ICT_registro'], 3)}, contando {G['municipios_registro']} municípios com "
                      "qualquer registro, inclusive polos de cursos em extinção."),
    indice("iir", valor=round(iir, 3), valor_txt=d(iir * 100) + "%", cor="crit",
           formula="IIR = municípios com oferta ativa ÷ municípios do estado",
           interp=f"{G['municipios_ativos']} de 246 municípios têm oferta ativa: {G['municipios_presencial']} com "
                  f"curso presencial e {so_polo} só com polo semipresencial. Outros {G['municipios_so_extincao']} "
                  "só têm oferta em extinção.",
           metodologia=f"Razão de cobertura municipal da oferta em atividade ({CENSO}).",
           limitacoes="Não pondera a população dos municípios. A edição 2024 contava todo registro, inclusive "
                      "polos EaD; os valores não são comparáveis."),
    indice("iva", valor=round(iva, 3), valor_txt=d(iva, 2), cor="medio",
           formula="IVA = vagas em cursos sem resultado no ENADE 2023 ÷ vagas ativas",
           interp=f"{d(G['pct_vagas_sem_avaliacao'])}% das vagas ({n(G['vagas_sem_avaliacao'])} de {n(vt)}) estão em "
                  f"cursos sem resultado no ENADE 2023, entre elas todas as {n(vs)} semipresenciais.",
           metodologia="Cruzamento, por código de curso, entre o Censo 2025 e o CPC 2023.",
           limitacoes="Corrigido nesta edição: a anterior dividia concluintes participantes do ENADE por vagas "
                      "(o que dava 0,91)."),
    indice("idp", valor=round(pct_priv / 100, 3), valor_txt=d(pct_priv) + "%",
           interp=f"{d(pct_priv)}% das vagas ativas são privadas; a rede pública responde por {d(pct_pub)}%.",
           metodologia=f"Parcela das vagas ativas em IES privadas ({CENSO}, TP_REDE)."),
    indice("ias"),
    indice("irr", valor=None, valor_txt="Não recalculado", cor="gap",
           interp="O valor publicado antes (0,62) dependia do IVA de 0,906 e de dois componentes qualitativos sem "
                  "cálculo documentado. Aguarda recalibração pelo autor.",
           limitacoes="Construção analítica; não é nota regulatória oficial."),
    indice("ipr", interp="Requer CNES por município cruzado com as regiões de saúde para cálculo por território "
                         "— não coberto pelo Censo da Educação Superior.",
           limitacoes="Dado a integrar — requer CNES por município cruzado com as regiões de saúde da SES-GO."),
    indice("iso", valor=None, valor_txt="Não recalculado", cor="gap",
           interp=f"O valor publicado antes (0,77) não se reproduz pela razão descrita. Como referência direta: "
                  f"{n(CNES_ATIVOS)} farmacêuticos em atividade para {n(vt)} vagas anuais = "
                  f"{d(CNES_ATIVOS / vt, 2)}.",
           limitacoes="Absorção real depende de RAIS/CAGED (fluxo de egressos): a integrar."),
    indice("iaf", valor=UGO["IAF"], valor_txt=d(UGO["IAF"]),
           formula=f"IAF = 100 × média(qualidade, parcela avaliada, 1 − ICT) ({CENSO} + ENADE 2023).",
           interp=f"Goiás ocupa a {pos('IAF')}, abaixo da mediana nacional ({d(R['IAF']['mediana'])}).",
           faixas=f"Mediana nacional: {d(R['IAF']['mediana'])} · Goiás: {R['IAF']['posicao']}º de 27 UFs",
           limitacoes="A 'parcela avaliada' segue o Observatório Nacional: concluintes participantes do ENADE ÷ "
                      f"vagas presenciais. Com as vagas dos cursos avaliados, o IAF seria {d(UGO['IAF_vagas'])} "
                      f"({R['IAF_vagas']['posicao']}º; mediana {d(R['IAF_vagas']['mediana'])}). Publicado "
                      f"nacionalmente: {d(UGO['IAF_registro'])}."),
    indice("icon", valor=UGO["ICON"], valor_txt=d(UGO["ICON"]), cor="medio",
           interp=f"Goiás ocupa a {pos('ICON')}: {G['municipios_fp']} municípios com Farmácia Popular para "
                  f"{G['municipios_ativos']} com oferta ativa, razão abaixo da mediana nacional.",
           faixas=f"Mediana nacional: {d(R['ICON']['mediana'])} · Goiás: {R['ICON']['posicao']}º de 27 UFs",
           metodologia=f"Municípios com Farmácia Popular (out/2026) ÷ municípios com oferta ativa ({CENSO}).",
           limitacoes=f"O indicador sobe quando a oferta encolhe. O Observatório Nacional publica "
                      f"{d(UGO['ICON_registro'])}, contando municípios com qualquer registro de curso."),
    indice("hhi", valor=round(G["HHI"], 3), valor_txt=d(G["HHI"], 3),
           formula=f"HHI = soma dos quadrados das parcelas das IES nas vagas presenciais ativas ({CENSO})",
           interp=f"Mercado pulverizado: {G['ies_com_vaga']} IES com vagas, sob {G['mantenedoras']} mantenedoras, "
                  "bem abaixo do limiar de concentração (0,25).",
           metodologia=f"Herfindahl–Hirschman sobre vagas presenciais ativas por IES ({CENSO}).",
           limitacoes=f"Não inclui as {n(vs)} vagas semipresenciais, que pertencem a uma só instituição."),
    indice("e", valor=round(1 - UGO["ICT"], 3), valor_txt=d(1 - UGO["ICT"], 3),
           interp=f"Complemento do ICT ({d(UGO['ICT'], 3)}). O valor de 2024 era 0,414.",
           limitacoes="Herda a definição e os limites do ICT."),
    indice("icon_deserto", valor=round(desert_fp, 2), valor_txt=d(desert_fp, 2),
           interp=f"{d(desert_fp * 100, 0)}% dos {G['desertos_ativos']} municípios sem oferta ativa já têm "
                  "Farmácia Popular.",
           metodologia="Interseção entre os municípios sem oferta ativa (Censo 2025) e a lista municipal da "
                       "Farmácia Popular de jun/2026 (última lista municipal disponível nesta extração)."),
]

D["cruzamentos"] = [
    {"id": "vp", "x": "Vagas", "y": "População",
     "calc": f"{n(vt)} vagas ÷ {d(G['populacao'] / 1e6, 2)} mi hab = {d(vt / G['populacao'] * 1000, 2)}/mil",
     "interp": f"{d(G['densidade'])} vagas por 100 mil habitantes, acima da densidade nacional "
               f"({d(BR['densidade'])}), mas com oferta ativa em só {G['municipios_ativos']} de 246 municípios."},
    {"id": "vi", "x": "Vagas", "y": "Farmacêuticos inscritos",
     "calc": f"{n(vt)} vagas (2025) vs {n(INSCRITOS)} inscritos no CRF-GO (2024)",
     "interp": f"A capacidade anual equivale a {d(vt / INSCRITOS * 100, 0)}% do estoque de inscritos no CRF-GO."},
    {"id": "va", "x": "Vagas", "y": "Farmacêuticos em atividade (CNES)",
     "calc": f"{n(vt)} vagas (2025) vs {n(CNES_ATIVOS)} em atividade (mai/2026)",
     "interp": f"A oferta anual de vagas é {d(vt / CNES_ATIVOS)} vezes o contingente em atividade registrado."},
    {"id": "ve", "x": "Vagas", "y": "Avaliação (ENADE)",
     "calc": f"{d(G['pct_vagas_sem_avaliacao'])}% das vagas em cursos sem resultado no ENADE 2023 "
             f"({n(G['vagas_sem_avaliacao'])} de {n(vt)})",
     "interp": "Inclui todas as vagas semipresenciais: o formato que substituiu a EaD ainda não foi avaliado."},
    {"id": "ma", "x": "Modalidade", "y": "Avaliação",
     "calc": f"Presencial = {d(pct(vp, vt))}% ({n(vp)}); semipresencial = {d(pct(vs, vt))}% ({n(vs)}); EaD = 0",
     "interp": f"Em 2025 não há curso de Farmácia a distância em atividade; {n(G['vagas_em_extincao'])} vagas EaD "
               f"constam em cursos em extinção, que ainda têm {n(G['matriculas_por_modalidade']['ead'])} matrículas "
               "em Goiás."},
    {"id": "mc", "x": "Município", "y": "Concentração",
     "calc": f"Goiânia = {d(G['goiania_pct'])}% da oferta presencial ({n(G['goiania_vagas'])} de {n(vp)} vagas)",
     "interp": f"Mais da metade da oferta presencial está na capital; {G['desertos_ativos']} municípios não têm "
               "oferta ativa."},
]

tl = [t for t in ANTES["timeline"] if t["ano"] != "2030"]
tl = [t for t in tl if not t["ev"].startswith("Observatório Nacional extrai")]
_pos = next(i for i, t in enumerate(tl) if t["ev"].startswith("Decreto 12.456")) + 1
tl.insert(_pos, {"ano": "2025", "ev": f"Censo 2025: nenhum curso de Farmácia EaD em atividade em Goiás; "
                                   f"{n(vt)} vagas ativas ({n(vs)} semipresenciais)", "t": "observado"})
tl.append({"ano": "2026", "ev": "INEP publica o Censo 2025 (26/nov); esta edição o incorpora", "t": "observado"})
tl += [t for t in ANTES["timeline"] if t["ano"] == "2030"]
D["timeline"] = tl

glos = [g for g in ANTES["glossario"] if g[0] != "Deserto formativo"]
glos.append(["Deserto formativo", "Município sem oferta ativa do curso de Farmácia (nem curso presencial, nem "
                                  "polo semipresencial)."])
glos.append(["Em extinção", "Curso que o Censo registra como extinto ou em extinção: não conta como capacidade; "
                            "seus estudantes continuam contados."])
D["glossario"] = glos

_cursos = G["cursos"]["presencial"] + G["cursos"]["semipresencial"] + G["cursos"]["ead"]
D["filtros"] = {
    "vagas": vt, "cursos": _cursos,
    "Presencial": {"vagas": vp, "cursos": G["cursos"]["presencial"]},
    "Semipresencial": {"vagas": vs, "cursos": G["cursos"]["semipresencial"]},
    "Privado": {"vagas": priv, "cursos": _cursos - G["cursos_publicos"]},
    "Público": {"vagas": G["publico_vagas"], "cursos": G["cursos_publicos"]},
    "Com avaliação": {"vagas": G["vagas_avaliadas"]}, "Sem avaliação": {"vagas": G["vagas_sem_avaliacao"]},
}

with open(AQUI / "current_data.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(D, f, ensure_ascii=False, indent=1)
print("[OK] current_data.json:", len(D["indices"]), "indices,", len(D["municipios_detalhe"]), "municipios")
