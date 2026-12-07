# -*- coding: utf-8 -*-
"""
Prova de metodo: recalcula 2024 a partir dos microdados (numeros_2024.json, de
dados_go.py) e compara, campo a campo, com o que a edicao de julho/2026 publicou.

Uso (de dentro de book-src/):
    python conferir_2024.py            # imprime e grava REPRODUCAO_2024.md
Sai com codigo 1 se algum item que deveria reproduzir deixar de reproduzir.
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PUB = json.load(open(AQUI.parent / "edicoes/censo-2024/book-src/current_data.json", encoding="utf-8"))
N = json.load(open(AQUI / "numeros_2024.json", encoding="utf-8"))
G, BR, U, R = N["goias"], N["brasil"], N["ufs"], N["ranking"]

ok, falha = [], []


def confere(item, publicado, calculado):
    (ok if publicado == calculado else falha).append((item, publicado, calculado))


kpi = [k["v"] for k in PUB["kpis"]]
confere("KPI IES com curso (qualquer registro)", kpi[0], G["ies_registro"])
confere("KPI vagas anuais", kpi[1], G["vagas_total"])
confere("KPI concentração em Goiânia (%)", kpi[2], G["goiania_pct"])
confere("KPI desertos formativos", kpi[3], G["desertos_registro"])
confere("KPI vagas sem ciclo (%) — fórmula publicada: 1 − participantes/vagas", kpi[4],
        round(100 * (1 - G["participantes_enade"] / G["vagas_total"]), 1))
confere("KPI densidade", kpi[6], G["densidade"])
confere("KPI dependência privada (%) — fórmula publicada: 1 − públicas/presenciais", kpi[7],
        round(100 * (1 - G["publico_vagas"] / G["vagas"]["presencial"]), 1))
confere("Vagas por modalidade [presencial, EaD]", PUB["modalidade_vagas"]["valores"],
        [G["vagas"]["presencial"], G["vagas"]["ead"]])
confere("Cursos por modalidade [presencial, EaD]", PUB["cursos_modalidade"]["valores"],
        [G["cursos"]["presencial"], G["cursos"]["ead"]])
confere("Municípios [com oferta, desertos]", PUB["cobertura_municipal"]["valores"],
        [G["municipios_registro"], G["desertos_registro"]])
confere("Top 8 municípios (nomes)", PUB["vagas_municipio"]["labels"], [a for a, _ in N["top_municipios"]])
confere("Top 8 municípios (vagas)", PUB["vagas_municipio"]["valores"], [b for _, b in N["top_municipios"]])
confere("Densidade das 27 UFs", dict(zip(PUB["densidade_uf"]["labels"], PUB["densidade_uf"]["valores"])),
        {u: d["vagas_por_100k"] for u, d in U.items()})
confere("Densidade Brasil", PUB["densidade_uf"]["media"], BR["densidade"])
confere("z de Goiás", PUB["densidade_uf"]["go_z"], G["densidade_z"])
confere("Média simples / desvio das UFs (A2)", [164.2, 125.0],
        [BR["densidade_media_uf"], BR["densidade_desvio_uf"]])
confere("Centro-Oeste, Brasil, Sudeste (vagas/100 mil)", PUB["centro_oeste"]["valores"],
        [N["regioes_densidade"]["Centro-Oeste"], BR["densidade"], N["regioes_densidade"]["Sudeste"]])
c = PUB["concentracao"]
confere("HHI por IES (0–10.000)", c["hhi"], round(G["HHI"] * 10000))
confere("HHI por mantenedora", c["hhi_mantenedora"], round(G["HHI_mantenedora"] * 10000))
confere("CR2 / CR10 (sobre vagas presenciais)", [c["cr2"], c["cr10"]],
        [round(G["CR2"] * 100, 1), round(G["CR10"] * 100, 1)])
confere("Mantenedoras", 35, G["mantenedoras"])
ctx = PUB["contexto"]
confere("População", ctx["pop"], G["populacao"])
confere("Matrículas / concluintes / taxa", [ctx["matriculas_total"], ctx["concluintes_total"], ctx["taxa_retencao"]],
        [G["matriculas"], G["concluintes"], G["pct_taxa_conclusao"]])
q = PUB["qualidade"]
confere("Qualidade GO [CC, IDD, CPC]", q["go"], [U["GO"]["CC"], round(U["GO"]["IDD"], 2), round(U["GO"]["CPC"], 2)])
confere("Qualidade Brasil [CC, IDD, CPC]", q["br"], [BR["CC"], BR["IDD"], BR["CPC"]])
confere("Corpo docente [doutores, mestres+, regime]", PUB["docente"]["valores"],
        [G["docente"][k] for k in ("doutores", "mestres", "regime")])
confere("Infraestrutura CPC", PUB["infraestrutura"]["valores"],
        [G["infra"][k] for k in ("didatico", "infraestrutura", "oportunidade")])
confere("Perfil discente (calculado do CENSO, não do questionário ENADE)", PUB["perfil_discente"]["valores"],
        [G["perfil"][k] for k in ("pct_mulheres", "pct_ppi", "pct_financiamento", "pct_noturno")])
confere("Polos EaD [registros, municípios]", [PUB["ead_polos"]["registros"], PUB["ead_polos"]["municipios"]],
        [G["polos_ativos"], G["polos_ativos_municipios"]])
confere("Municípios só com polo EaD", 56, G["municipios_so_polo_ativo"])
confere("Ranking top 15 IES (vagas)", [x["vagas"] for x in PUB["ranking_ies"]],
        [x["vagas"] for x in N["ranking_ies"][:15]])
confere("Ranking top 15 IES (nomes)", sorted(x["nome"].upper() for x in PUB["ranking_ies"]),
        sorted(x["nome"].upper() for x in N["ranking_ies"][:15]))

campos = ("vagas", "vagas_presencial", "vagas_ead", "matriculas", "ingressos", "concluintes", "n_cursos", "n_ies")
confere("Detalhe municipal: conjunto de municípios", sorted(PUB["municipios_detalhe"]), sorted(N["municipios"]))
difs = [(cod, k) for cod, m in PUB["municipios_detalhe"].items() for k in campos
        if N["municipios"].get(cod, {}).get(k) != m[k]]
confere(f"Detalhe municipal: {len(PUB['municipios_detalhe']) * len(campos)} valores", [], difs[:10])

for nome, r in PUB["regioes_saude"]["por_regiao"].items():
    muns = [N["municipios"][c] for c, v in PUB["municipio_regiao"].items()
            if v["regiao"] == nome and c in N["municipios"]]
    confere(f"Região {nome} [municípios, vagas, cursos, matrículas]",
            [r["municipios_oferta"], r["vagas"], r["cursos"], r["matriculas"]],
            [len(muns), sum(m["vagas"] for m in muns), sum(m["n_cursos"] for m in muns),
             sum(m["matriculas"] for m in muns)])

confere("Posições [densidade, ICT, IAF, ICON, CC]", [13, 15, 18, 8, 17],
        [R[k]["posicao"] for k in ("vagas_por_100k", "ICT", "IAF_participantes", "ICON", "CC")])
confere("ICT / IAF / ICON de Goiás", [0.586, 30.0, 2.7], [U["GO"][k] for k in ("ICT", "IAF_participantes", "ICON")])
confere("Medianas ICT / IAF / ICON", [0.548, 33.3, 1.9],
        [round(R["ICT"]["mediana"], 3), R["IAF_participantes"]["mediana"], R["ICON"]["mediana"]])
confere("Farmácia Popular (municípios GO)", 205, G["municipios_fp"])
confere("Brasil: % EaD das vagas", 68.8, BR["pct_ead"])
confere("Brasil: taxa de conclusão", 10.6, BR["taxa_conclusao"])
confere("'1.281 IES no Brasil' = soma das IES por UF", 1281, BR["soma_ies_por_uf"])
confere("Maiores 5 densidades", [["DF", 502.2], ["RJ", 380.4], ["PE", 363.3], ["MS", 358.3], ["PR", 304.4]],
        G["maiores_5_densidade"])
confere("ICON-deserto (0,76 publicado)", 0.76,
        round(G["desertos_registro_com_fp"] / G["desertos_registro"], 2))
confere("ISO (0,77) = farmacêuticos CNES ÷ vagas, como descrito", 0.77, round(3408 / G["vagas_total"], 2))

mil = lambda v: f"{v:,}".replace(",", ".")

linhas = [
    "# Reprodução da edição de julho/2026 (Censo 2024)",
    "",
    "Gerado por `book-src/conferir_2024.py` a partir dos microdados de 2024, pelo mesmo código que",
    "calcula 2025 (`dados_go.py`).",
    "",
    f"**{len(ok)} itens reproduzidos exatamente; {len(falha)} não reproduzidos.**",
    "",
    "## Não reproduzidos",
    "",
    "| Item | Publicado | Recalculado |",
    "|---|---|---|",
]
linhas += [f"| {i} | {p} | {c} |" for i, p, c in falha]
linhas += [
    "",
    "- **ICON-deserto**: 76% não sai de nenhuma competência recente da Farmácia Popular (jun/2026 dá 77,2%;",
    "  dez/2025 dá 76,6%). A edição 2025 usa a lista municipal de jun/2026 e declara isso.",
    "- **ISO**: 0,77 não é a razão descrita (3.408 ÷ 8.887 = 0,38). Corresponde ao valor antigo 0,35",
    "  multiplicado por 19.589 ÷ 8.887. A edição 2025 não recalcula o ISO.",
    "",
    "## Reproduzidos, mas com erro de definição na edição publicada",
    "",
    "Estes números saem da fórmula usada, e a fórmula não diz o que o texto dizia. A edição 2025 corrige.",
    "",
    "1. **\"90,6% das vagas sem ciclo ENADE 2023\"**: o numerador \"831 vagas avaliadas\" é o número de",
    "   **concluintes participantes** do ENADE (pessoas). Somando as vagas dos "
    f"{G['cursos_cpc']} cursos com resultado,",
    f"   são {mil(G['vagas_avaliadas'])} de {mil(G['vagas_total'])} vagas, e o percentual sem avaliação em 2024 é "
    f"**{str(G['pct_vagas_sem_avaliacao']).replace('.', ',')}%**.",
    f"2. **\"Oferta presencial em 75 municípios\"**: 75 inclui polos EaD. Com curso presencial eram **{G['municipios_presencial']}**.",
    f"3. **\"93,1% privadas / 613 vagas públicas\"**: 6,9% é a parcela pública das vagas **presenciais**",
    f"   (502 de 7.247). Sobre o total, as públicas são 502 de 8.887 (5,6%); 613 não existe no Censo.",
    f"4. **\"67 IES sob 35 mantenedoras\"**: 67 conta toda instituição com algum registro (inclusive só polo);",
    f"   as 35 mantenedoras são das {G['ies_com_vaga']} instituições com vaga.",
    f"5. **\"1.281 IES no Brasil\"**: é a soma por UF; instituições distintas eram **{BR['n_ies']}**.",
    "6. **CR2/CR10/HHI** são calculados sobre vagas presenciais, e o texto os apresentava sobre o total;",
    "   o mesmo vale para os \"57,7% do total\" do Quadro 5.1 e os \"15,3%\" da maior instituição.",
    "7. **Perfil discente** atribuído ao questionário do ENADE: os quatro percentuais vêm do Censo.",
    "8. **\"Mediana regional\"** na Figura 10.0: os valores são a densidade agregada de cada região.",
    "9. **IAF**: usava os mesmos participantes do ENADE como \"vagas avaliadas\".",
    f"   Com as vagas dos cursos avaliados, o IAF de Goiás em 2024 é {str(U['GO']['IAF']).replace('.', ',')} (não 30,0).",
    "10. **Conceito ENADE 2,48** (Goiás) não se reproduz pela planilha do CPC (ENADE contínuo ponderado:",
    f"    {G['enade_continuo_ponderado']}); vem de `etl/qualidade_uf.csv` do observatório nacional e foi mantido.",
    "11. A **planilha Excel** baixada pelo painel ainda trazia os números da edição e-MEC (19.589 vagas).",
]
(AQUI / "REPRODUCAO_2024.md").write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")

print(f"{len(ok)} reproduzidos, {len(falha)} nao reproduzidos")
for i, p, c in falha:
    print(f"  - {i}: publicado={str(p)[:80]} calculado={str(c)[:80]}")
ESPERADAS = {"ICON-deserto (0,76 publicado)", "ISO (0,77) = farmacêuticos CNES ÷ vagas, como descrito"}
sys.exit(1 if {i for i, _, _ in falha} - ESPERADAS else 0)
