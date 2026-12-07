# -*- coding: utf-8 -*-
"""
Calcula, a partir dos microdados do Censo da Educacao Superior, todo numero de
Goias (e as comparacoes com as 27 UFs) usado no painel e no livro.

Uso (de dentro de book-src/):
    python dados_go.py --ano 2024 --censo-dir <dir> --saida numeros_2024.json
    python dados_go.py --ano 2025 --censo-dir <dir> --saida numeros_2025.json

<dir> tem MICRODADOS_CADASTRO_CURSOS_<ano>.CSV e MICRODADOS_ED_SUP_IES_<ano>.CSV.
Ate 2024 sao os arquivos do INEP; para 2025 sao os gerados por
etl/censo2025_adaptador.py do observatorio-formacao-farmaceutica (--rotulo FARMACIA),
que traduz as sete tabelas novas e aborta se os totais nao fecharem.

Regras (2025 em diante, quando existe TP_SITUACAO):
  - CAPACIDADE (vagas, cursos, instituicoes, municipios, polos) conta so o que
    esta em atividade (TP_SITUACAO = 1); o restante sai em campos proprios.
  - PESSOAS (matriculas, ingressantes, concluintes, perfil) nao sao filtradas.
  - TP_MODALIDADE_ENSINO: 1 presencial, 2 a distancia, 3 semipresencial.

  - POLO: local de oferta com registro na tabela de alunos (tabela_aluno, nivel 3).
    A contagem com todos os locais declarados (tabela_local_oferta) sai a parte.

Os indices (ICT, IAF, ICON, HHI) usam as formulas do Observatorio Nacional sobre
a oferta em atividade. As variantes saem com sufixo: _registro (conta municipios
com qualquer registro, como o Nacional publica) e IAF_vagas.
"""
import argparse
import json
import os
import sys
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
CPC_XLSX = os.environ.get(
    "OBS_CPC_XLSX",
    "G:/Meu Drive/Works/Projetos Dev_IA/CLAUDE IA/observatorio_farmaceutico/CPC_2023.xlsx")

MUN_TOTAL_UF = {
    "AC": 22, "AL": 102, "AM": 62, "AP": 16, "BA": 417, "CE": 184, "DF": 1, "ES": 78,
    "GO": 246, "MA": 217, "MG": 853, "MS": 79, "MT": 142, "PA": 144, "PB": 223,
    "PE": 185, "PI": 224, "PR": 399, "RJ": 92, "RN": 167, "RO": 52, "RR": 15,
    "RS": 497, "SC": 295, "SE": 75, "SP": 645, "TO": 139}
REGIOES = {
    "Norte": ["AC", "AP", "AM", "PA", "RO", "RR", "TO"],
    "Nordeste": ["AL", "BA", "CE", "MA", "PB", "PE", "PI", "RN", "SE"],
    "Centro-Oeste": ["GO", "MT", "MS", "DF"],
    "Sudeste": ["ES", "MG", "RJ", "SP"],
    "Sul": ["PR", "RS", "SC"]}
CATEGORIA = {"1": "Pública Federal", "2": "Pública Estadual", "3": "Pública Municipal",
             "4": "Privada", "5": "Privada", "7": "Especial"}
GOIANIA = "5208707"


def norm(s):
    s = unicodedata.normalize("NFD", str(s).upper())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip()


def pct(a, b, casas=1):
    return round(float(a) / float(b) * 100, casas) if b else None


def hhi(vagas):
    t = sum(vagas)
    return round(sum((v / t) ** 2 for v in vagas), 4) if t else None


def cr(vagas, n):
    t = sum(vagas)
    return round(sum(sorted(vagas, reverse=True)[:n]) / t, 4) if t else None


def posicao(valores, uf, maior_primeiro):
    """Posicao de `uf` no ranking (empate decidido pela sigla, como no publicado)."""
    ordem = sorted(((v, u) for u, v in valores.items() if v is not None),
                   reverse=maior_primeiro)
    return [u for _, u in ordem].index(uf) + 1


def ler(censo_dir, ano):
    d = Path(censo_dir)
    df = pd.read_csv(d / f"MICRODADOS_CADASTRO_CURSOS_{ano}.CSV", sep=";",
                     encoding="latin-1", dtype=str, low_memory=False)
    df = df[df["NO_CINE_ROTULO"].map(norm) == "FARMACIA"].copy()
    if df.empty:
        sys.exit("Nenhum curso com rotulo CINE 'Farmacia'.")
    desconhecidas = set(df["TP_MODALIDADE_ENSINO"].dropna()) - {"1", "2", "3"}
    if desconhecidas:
        sys.exit(f"Modalidade desconhecida: {desconhecidas}")
    for c in [c for c in df.columns if c.startswith("QT_")]:
        df[c] = pd.to_numeric(df[c], errors="coerce")  # NaN = suprimido, nunca 0
    if "TP_SITUACAO" in df.columns:
        sit = df["TP_SITUACAO"].fillna("")
        if set(sit) - {"1", "2", "3"}:
            sys.exit(f"TP_SITUACAO desconhecida ou vazia: {set(sit) - {'1', '2', '3'}}")
    else:
        sit = pd.Series("1", index=df.index)  # ate 2024 o Censo nao distinguia
    ies = pd.read_csv(d / f"MICRODADOS_ED_SUP_IES_{ano}.CSV", sep=";", encoding="latin-1",
                      dtype=str, low_memory=False)
    uf_ies = dict(zip(ies["CO_IES"], ies["SG_UF_IES"]))
    extra = pd.DataFrame({
        "ATIVO": sit == "1",
        # sede de curso EaD/semipresencial nao tem UF: vale a da mantenedora
        "UF_CAP": [u if isinstance(u, str) else uf_ies.get(i)
                   for u, i in zip(df["SG_UF"], df["CO_IES"])],
        "NOME_IES": df["CO_IES"].map(dict(zip(ies["CO_IES"], ies["NO_IES"]))),
        "CO_MANT": df["CO_IES"].map(dict(zip(ies["CO_IES"], ies["CO_MANTENEDORA"]))),
    }, index=df.index)
    return pd.concat([df, extra], axis=1).copy()   # copy: desfragmenta


def ler_cpc():
    c = pd.read_excel(CPC_XLSX, sheet_name="CPC_2023", dtype=str)
    c.columns = [x.strip() for x in c.columns]
    f = c[c["Área de Avaliação"].map(norm) == "FARMACIA"].copy()
    cols = {
        "enade": "Conceito Enade (Contínuo)", "cpc": "CPC (Contínuo)",
        "idd": "Nota Padronizada - IDD", "part": "Nº de Concluintes Participantes",
        "dout": "Nota Bruta - Doutores", "mest": "Nota Bruta - Mestres",
        "reg": "Nota Bruta – Regime de Trabalho",
        "didatico": "Nota Bruta – Organização Didático-Pedagógica",
        "infra": "Nota Bruta – Infraestrutura e Instalações Físicas",
        "oport": "Nota Bruta – Oportunidade de Ampliação da Formação"}
    for k, col in cols.items():
        f[k] = pd.to_numeric(f[col].astype(str).str.replace(",", ".", regex=False),
                             errors="coerce")
    f["uf"] = f["Sigla da UF"].map(norm)
    f["curso"] = f["Código do Curso"].astype(str).str.strip()
    return f


def ponderada(g, col):
    s = g.dropna(subset=[col])
    w = s["part"].fillna(0)
    return float((s[col] * w).sum() / w.sum()) if w.sum() else None


def calcular(censo_dir, ano, local_oferta=None):
    ext = json.load(open(AQUI / "insumos_externos.json", encoding="utf-8"))
    chave = str(ano)
    pop = ext["populacao"][chave]["uf"]
    mun_fp = ext["municipios_fp"][chave]["uf"]
    conceito = ext["conceito_enade_uf"]
    participantes = ext["participantes_enade_uf"]
    df = ler(censo_dir, ano)
    cpc = ler_cpc()
    avaliados = set(cpc[cpc["enade"].notna()]["curso"])

    mod = df["TP_MODALIDADE_ENSINO"]
    cap = df[df["TP_DIMENSAO"].isin(["1", "3"])]          # linhas com vagas
    cap_at = cap[cap["ATIVO"]]

    # ── 27 UFs ────────────────────────────────────────────────────────────────
    ufs = {}
    for uf in sorted(MUN_TOTAL_UF):
        aqui = df[df["SG_UF"] == uf]
        pres = aqui[(aqui["TP_DIMENSAO"] == "1") & aqui["ATIVO"]]
        c_uf = cap_at[cap_at["UF_CAP"] == uf]
        v_pres = int(pres["QT_VG_TOTAL"].sum())
        v_ead = int(c_uf[c_uf["TP_MODALIDADE_ENSINO"] == "2"]["QT_VG_TOTAL"].sum())
        v_semi = int(c_uf[c_uf["TP_MODALIDADE_ENSINO"] == "3"]["QT_VG_TOTAL"].sum())
        v_cap = int(pres[pres["IN_CAPITAL"] == "1"]["QT_VG_TOTAL"].sum())
        por_ies = aqui.assign(v=aqui["QT_VG_TOTAL"].where(aqui["ATIVO"], 0)) \
                      .groupby("CO_IES")["v"].sum().tolist()
        mun_reg = aqui["NO_MUNICIPIO"].map(norm).nunique()          # qualquer registro
        mun_at = aqui[aqui["ATIVO"]]["NO_MUNICIPIO"].map(norm).nunique()
        v_aval = int(pres[pres["CO_CURSO"].isin(avaliados)]["QT_VG_TOTAL"].sum())
        mt = MUN_TOTAL_UF[uf]
        d = {"vagas_presencial": v_pres, "vagas_ead": v_ead, "vagas_semipresencial": v_semi,
             "vagas_total": v_pres + v_ead + v_semi, "populacao": pop[uf],
             "municipios_registro": mun_reg, "municipios_ativos": mun_at,
             "n_ies_registro": int(aqui["CO_IES"].nunique()),
             "HHI": hhi(por_ies), "CR2": cr(por_ies, 2), "CR10": cr(por_ies, 10),
             "vagas_capital": v_cap, "vagas_avaliadas_cursos": v_aval,
             "CC": conceito.get(uf), "participantes_enade": participantes.get(uf)}
        d["vagas_por_100k"] = round(d["vagas_total"] / pop[uf] * 1e5, 1)
        g = cpc[cpc["uf"] == uf]
        d["IDD"] = round(ponderada(g, "idd"), 3) if ponderada(g, "idd") is not None else None
        d["CPC"] = round(ponderada(g, "cpc"), 3) if ponderada(g, "cpc") is not None else None
        # municipios: so os com oferta em atividade. "_registro" conta tambem polos de
        # cursos em extincao (como o Observatorio Nacional publica); ate 2024 e igual.
        def ict_com(mun):
            return (0.5 * v_cap / v_pres + 0.5 * (1 - mun / mt)) if v_pres else None
        for sufixo, mun in (("", mun_at), ("_registro", mun_reg)):
            d["ICT" + sufixo] = round(ict_com(mun), 4) if v_pres else None
            d["ICON" + sufixo] = (round(mun_fp[uf] / mun, 1)
                                  if mun and mun_fp.get(uf) is not None else None)
        # IAF: o publicado usa participantes do ENADE como "vagas avaliadas";
        # IAF_vagas usa as vagas dos cursos que tem resultado no ENADE 2023.
        for nome, numer, mun in (("IAF", participantes.get(uf), mun_at),
                                 ("IAF_registro", participantes.get(uf), mun_reg),
                                 ("IAF_vagas", v_aval, mun_at)):
            ict = ict_com(mun)
            if ict is None or d["CC"] is None or numer is None:
                d[nome] = None
            else:
                d[nome] = round(100 * ((d["CC"] - 1) / 4 + numer / v_pres + (1 - ict)) / 3, 1)
        ufs[uf] = d

    ranking = {}
    for campo, maior in (("vagas_por_100k", True), ("ICT", False), ("IAF", True), ("ICON", True),
                         ("CC", True), ("IDD", True), ("CPC", True), ("ICT_registro", False),
                         ("ICON_registro", True), ("IAF_registro", True), ("IAF_vagas", True)):
        valores = {u: d[campo] for u, d in ufs.items() if d[campo] is not None}
        ranking[campo] = {"go": ufs["GO"][campo], "posicao": posicao(valores, "GO", maior),
                          "n": len(valores), "mediana": round(float(np.median(list(valores.values()))), 4)}

    dens = [d["vagas_por_100k"] for d in ufs.values()]
    media, desvio = float(np.mean(dens)), float(np.std(dens))
    densidade = lambda lista: round(sum(ufs[u]["vagas_total"] for u in lista)
                                    / sum(ufs[u]["populacao"] for u in lista) * 1e5, 1)
    # medias nacionais de qualidade, ponderadas pelos participantes do ENADE
    def media_br(campo):
        xs = [(d[campo], d["participantes_enade"]) for d in ufs.values()
              if d[campo] is not None and d["participantes_enade"]]
        return round(sum(a * b for a, b in xs) / sum(b for _, b in xs), 2)

    # ── Brasil ────────────────────────────────────────────────────────────────
    br = {
        "vagas_total": int(cap_at["QT_VG_TOTAL"].sum()),
        "vagas_presencial": int(cap_at[cap_at["TP_MODALIDADE_ENSINO"] == "1"]["QT_VG_TOTAL"].sum()),
        "vagas_ead": int(cap_at[cap_at["TP_MODALIDADE_ENSINO"] == "2"]["QT_VG_TOTAL"].sum()),
        "vagas_semipresencial": int(cap_at[cap_at["TP_MODALIDADE_ENSINO"] == "3"]["QT_VG_TOTAL"].sum()),
        "vagas_em_extincao": int(cap[~cap["ATIVO"]]["QT_VG_TOTAL"].sum()),
        "n_ies": int(df["CO_IES"].nunique()),
        "n_ies_ativas": int(df[df["ATIVO"]]["CO_IES"].nunique()),
        "soma_ies_por_uf": sum(d["n_ies_registro"] for d in ufs.values()),
        "matriculas": int(df["QT_MAT"].sum()), "concluintes": int(df["QT_CONC"].sum()),
        "densidade": densidade(list(ufs)), "densidade_media_uf": round(media, 1),
        "densidade_desvio_uf": round(desvio, 1),
        "CC": media_br("CC"), "IDD": media_br("IDD"), "CPC": media_br("CPC"),
    }
    br["pct_ead"] = pct(br["vagas_ead"], br["vagas_total"])
    br["pct_semipresencial"] = pct(br["vagas_semipresencial"], br["vagas_total"])
    br["taxa_conclusao"] = pct(br["concluintes"], br["matriculas"])

    # ── Goias ─────────────────────────────────────────────────────────────────
    go = df[df["SG_UF"] == "GO"]
    go_at = go[go["ATIVO"]]
    pres = go_at[go_at["TP_DIMENSAO"] == "1"]
    cap_go = cap[cap["UF_CAP"] == "GO"]
    cap_go_at = cap_go[cap_go["ATIVO"]]
    cap_go_ex = cap_go[~cap_go["ATIVO"]]
    por_mod = lambda d, col: {m: int(d[d["TP_MODALIDADE_ENSINO"] == c][col].sum())
                              for m, c in (("presencial", "1"), ("ead", "2"), ("semipresencial", "3"))}
    vt = int(cap_go_at["QT_VG_TOTAL"].sum())
    com_vaga = cap_go_at[cap_go_at["QT_VG_TOTAL"] > 0]
    vagas_mant = com_vaga.groupby("CO_MANT")["QT_VG_TOTAL"].sum().tolist()
    polos = go[go["TP_DIMENSAO"] == "2"]
    polos_at, polos_ex = polos[polos["ATIVO"]], polos[~polos["ATIVO"]]
    muns = lambda d: set(d["CO_MUNICIPIO"].dropna())
    m_reg, m_at, m_pres = muns(go), muns(go_at), muns(pres)
    m_semi = muns(polos_at)

    publico = lambda d: int(d[d["TP_REDE"] == "1"]["QT_VG_TOTAL"].sum())
    aval = int(cap_go_at[cap_go_at["CO_CURSO"].isin(avaliados)]["QT_VG_TOTAL"].sum())
    cpc_go = cpc[cpc["uf"] == "GO"]

    # perfil: metodo nacional (so linhas com o recorte divulgado)
    def divulgado(cols):
        return go[go[cols].notna().all(axis=1)]
    sexo = divulgado(["QT_ING_FEM"])
    cores = ["QT_ING_BRANCA", "QT_ING_PRETA", "QT_ING_PARDA", "QT_ING_AMARELA", "QT_ING_INDIGENA"]
    cor = divulgado(cores)
    fins = ["QT_ING_FIES", "QT_ING_PROUNII", "QT_ING_PROUNIP"]
    fin = divulgado(fins)
    noturno = go["QT_VG_TOTAL_NOTURNO"].sum()
    diurno = go["QT_VG_TOTAL_DIURNO"].sum()
    ing = int(go["QT_ING"].sum())
    perfil = {
        "pct_mulheres": pct(sexo["QT_ING_FEM"].sum(), sexo["QT_ING"].sum()),
        "pct_ppi": pct(cor[["QT_ING_PRETA", "QT_ING_PARDA", "QT_ING_INDIGENA"]].sum().sum(),
                       cor[cores].sum().sum()),
        "pct_financiamento": pct(fin[fins].sum().sum(), fin["QT_ING"].sum()),
        "pct_noturno": pct(noturno, diurno + noturno),
        "cobertura_sexo": pct(sexo["QT_ING"].sum(), ing),
        "cobertura_cor": pct(cor["QT_ING"].sum(), ing),
        "cobertura_financiamento": pct(fin["QT_ING"].sum(), ing),
    }

    # municipios
    municipios = {}
    for cod, g in go.groupby("CO_MUNICIPIO"):
        a = g[g["ATIVO"]]
        municipios[str(cod)] = {
            "nome": g["NO_MUNICIPIO"].iloc[0],
            "vagas": int(a["QT_VG_TOTAL"].sum()),
            "vagas_presencial": int(a[a["TP_MODALIDADE_ENSINO"] == "1"]["QT_VG_TOTAL"].sum()),
            "vagas_ead": int(a[a["TP_MODALIDADE_ENSINO"] == "2"]["QT_VG_TOTAL"].sum()),
            "matriculas": int(g["QT_MAT"].sum()), "ingressos": int(g["QT_ING"].sum()),
            "concluintes": int(g["QT_CONC"].sum()),
            "n_cursos": int(len(a)), "n_ies": int(a["CO_IES"].nunique()),
            "n_cursos_extincao": int(len(g) - len(a)),
            "ativo": bool(len(a)), "presencial": str(cod) in m_pres,
            "polo_ativo": str(cod) in muns(a[a["TP_DIMENSAO"] == "2"])}

    # ranking de IES: vagas presenciais ativas em Goias (metodo publicado)
    por_ies = []
    for cod, g in pres.groupby("CO_IES"):
        por_ies.append({"co_ies": cod, "nome": g["NOME_IES"].iloc[0],
                        "vagas": int(g["QT_VG_TOTAL"].sum()),
                        "categoria": CATEGORIA.get(g["TP_CATEGORIA_ADMINISTRATIVA"].iloc[0], "?")})
    por_ies.sort(key=lambda x: (-x["vagas"], norm(x["nome"])))
    sedes_nao_presenciais = [
        {"co_ies": r["CO_IES"], "nome": r["NOME_IES"],
         "modalidade": {"2": "EaD", "3": "Semipresencial"}[r["TP_MODALIDADE_ENSINO"]],
         "ativo": bool(r["ATIVO"]), "vagas": int(r["QT_VG_TOTAL"])}
        for _, r in cap_go[cap_go["TP_DIMENSAO"] == "3"].iterrows()]

    top8 = sorted((m for m in municipios.values() if m["vagas_presencial"] > 0),
                  key=lambda m: -m["vagas_presencial"])[:8]
    v_pres = int(pres["QT_VG_TOTAL"].sum())
    v_goiania = municipios[GOIANIA]["vagas_presencial"]
    fp6 = set(ext["fp_go_municipios"]["codigos6"])
    ibge = [f["properties"]["id"] for f in
            json.load(open(AQUI / "go_geo.json", encoding="utf-8"))["features"]]
    desertos_ativos = [c for c in ibge if c not in m_at]
    desertos_registro = [c for c in ibge if c not in m_reg]

    g = {
        "vagas_total": vt, "vagas": por_mod(cap_go_at, "QT_VG_TOTAL"),
        "vagas_em_extincao": int(cap_go_ex["QT_VG_TOTAL"].sum()),
        "vagas_em_extincao_por_modalidade": por_mod(cap_go_ex, "QT_VG_TOTAL"),
        "cursos": por_mod(com_vaga, "QT_CURSO"),
        "cursos_em_extincao": int(cap_go_ex["QT_CURSO"].sum()),
        "ies_registro": int(go["CO_IES"].nunique()),
        "ies_ativas": int(go_at["CO_IES"].nunique()),
        "ies_presenciais": int(pres["CO_IES"].nunique()),
        "ies_com_vaga": int(com_vaga["CO_IES"].nunique()),
        "mantenedoras": len(vagas_mant), "HHI_mantenedora": hhi(vagas_mant),
        "HHI": ufs["GO"]["HHI"], "CR2": ufs["GO"]["CR2"], "CR10": ufs["GO"]["CR10"],
        "goiania_vagas": v_goiania, "goiania_pct": pct(v_goiania, v_pres),
        "municipios_registro": len(m_reg), "municipios_ativos": len(m_at),
        "municipios_presencial": len(m_pres), "municipios_polo_ativo": len(m_semi),
        "municipios_so_polo_ativo": len(m_semi - m_pres),
        "municipios_so_extincao": len(m_reg - m_at),
        "desertos_ativos": len(desertos_ativos), "desertos_registro": len(desertos_registro),
        "desertos_ativos_com_fp": sum(c[:6] in fp6 for c in desertos_ativos),
        "desertos_registro_com_fp": sum(c[:6] in fp6 for c in desertos_registro),
        "municipios_fp": mun_fp["GO"],
        "polos_ativos": int(len(polos_at)), "polos_ativos_municipios": len(muns(polos_at)),
        "polos_extincao": int(len(polos_ex)), "polos_extincao_municipios": len(muns(polos_ex)),
        "publico_vagas": publico(cap_go_at), "publico_vagas_presencial": publico(pres),
        "cursos_publicos": int(com_vaga[com_vaga["TP_REDE"] == "1"]["QT_CURSO"].sum()),
        "matriculas": int(go["QT_MAT"].sum()), "ingressos": ing,
        "concluintes": int(go["QT_CONC"].sum()),
        "matriculas_por_modalidade": por_mod(go, "QT_MAT"),
        "vagas_avaliadas": aval, "vagas_sem_avaliacao": vt - aval,
        "pct_vagas_sem_avaliacao": pct(vt - aval, vt),
        "participantes_enade": participantes["GO"],
        "cursos_cpc": int(len(cpc_go)),
        "cursos_cpc_no_censo": int(cap_go_at[cap_go_at["CO_CURSO"].isin(set(cpc_go["curso"]))]["CO_CURSO"].nunique()),
        "populacao": pop["GO"], "pop_ano": ext["populacao"][chave]["ano"],
        "densidade": ufs["GO"]["vagas_por_100k"],
        "densidade_z": round((ufs["GO"]["vagas_por_100k"] - media) / desvio, 2),
        "maiores_5_densidade": [[u, d["vagas_por_100k"]] for u, d in
                                sorted(ufs.items(), key=lambda kv: -kv[1]["vagas_por_100k"])[:5]],
        "perfil": perfil,
        "docente": {"doutores": round(ponderada(cpc_go, "dout") * 100, 1),
                    "mestres": round(ponderada(cpc_go, "mest") * 100, 1),
                    "regime": round(ponderada(cpc_go, "reg") * 100, 1)},
        "infra": {"didatico": round(ponderada(cpc_go, "didatico"), 2),
                  "infraestrutura": round(ponderada(cpc_go, "infra"), 2),
                  "oportunidade": round(ponderada(cpc_go, "oport"), 2)},
        "enade_continuo_ponderado": round(ponderada(cpc_go, "enade"), 2),
        "cursos_idd": int(cpc_go["idd"].notna().sum()),
    }
    g["pct_taxa_conclusao"] = pct(g["concluintes"], g["matriculas"])
    if local_oferta:      # sensibilidade: todos os locais declarados, com ou sem aluno
        ativos = set(df[df["ATIVO"]]["CO_CURSO"])
        declarados = set()
        for bloco in pd.read_csv(local_oferta, sep=";", encoding="utf-8-sig", dtype=str, chunksize=100_000,
                                 usecols=["SG_UF_LO", "CO_MUNICIPIO_LO", "CO_CURSO"]):
            declarados |= set(bloco[(bloco["SG_UF_LO"] == "GO") & bloco["CO_CURSO"].isin(ativos)]["CO_MUNICIPIO_LO"])
        g["municipios_ativos_polos_declarados"] = len(declarados | m_pres)
    return {
        "ano": ano, "goias": g, "brasil": br, "ufs": ufs, "ranking": ranking,
        "regioes_densidade": {r: densidade(l) for r, l in REGIOES.items()},
        "municipios": municipios, "ranking_ies": por_ies,
        "sedes_nao_presenciais": sedes_nao_presenciais,
        "top_municipios": [[m["nome"], m["vagas_presencial"]] for m in top8],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ano", type=int, required=True)
    ap.add_argument("--censo-dir", required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--local-oferta", help="2025+: ces<ano>_microdados_tabela_local_oferta.csv")
    a = ap.parse_args()
    out = calcular(a.censo_dir, a.ano, a.local_oferta)
    with open(a.saida, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    g = out["goias"]
    print(f"[OK] {a.saida}: GO {g['vagas_total']} vagas ativas {g['vagas']}, "
          f"{g['vagas_em_extincao']} em extincao; BR {out['brasil']['vagas_total']} "
          f"({out['brasil']['vagas_em_extincao']} em extincao)")


if __name__ == "__main__":
    main()
