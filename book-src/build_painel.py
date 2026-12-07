# -*- coding: utf-8 -*-
"""
Gera ../index.html (painel, edicao Censo 2025) a partir do painel preservado de
julho/2026 (edicoes/censo-2024/index.html): troca os textos fixos, o bloco DATA,
a planilha Excel e o PDF embutidos. Cada troca exige exatamente a quantidade de
ocorrencias esperada; se o texto de origem mudar, o script para.

Uso (de dentro de book-src/, depois de montar_data.py e build_edition_v2.py):
    python build_painel.py
"""
import base64
import io
import json
import re
from pathlib import Path

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from pypdf import PdfReader

from book_numeros import *  # noqa: F401,F403
from book_numeros import P as PCT

RAIZ = AQUI.parent
html = (RAIZ / "edicoes/censo-2024/index.html").read_text(encoding="utf-8")
PDF = (RAIZ / "CRF-GO_Livro_Formacao_Farmaceutica_GO.pdf").read_bytes()
leitor = PdfReader(io.BytesIO(PDF))
PAGINAS = len(leitor.pages)
# numero impresso da pagina em que comeca o sumario executivo (a capa nao conta)
P_RESUMO = next(i for i, p in enumerate(leitor.pages)
                if i > 9 and (p.extract_text() or "").count("Principais achados"))

# O bloco de dados e os anexos sao trocados a parte: fora do alcance das trocas de texto.
blocos = {}


def guardar(chave, padrao):
    global html
    m = re.search(padrao, html, flags=re.S)
    assert m, chave
    blocos[chave] = m.group(2)
    html = html[:m.start(2)] + f"@@{chave}@@" + html[m.end(2):]


guardar("DATA", r'(<script id="obs-data" type="application/json">)(.*?)</script>')
guardar("PDF", r'(window\.PDF_B64=")([^"]*)')
guardar("XLSX", r'(window\.XLSX_B64=")([^"]*)')


def troca(antes, depois, vezes=1):
    global html
    achados = html.count(antes)
    assert achados == vezes, f"esperava {vezes}x, achei {achados}x: {antes[:90]!r}"
    html = html.replace(antes, depois)


NV, G_ = n(VT), G
gap = '<span class="gapmark">Dado a integrar</span>'

# ── cabecalho, menu e pagina inicial ─────────────────────────────────────────
troca("<title>Observatório da Formação Farmacêutica em Goiás</title>",
      "<title>Observatório da Formação Farmacêutica em Goiás — Censo 2025</title>")
troca("Fonte-base: Censo INEP 2024, ENADE/CPC 2023, IBGE 2025, CNES, Farmácia Popular, Observatório Nacional (27/06/2026).",
      f"<b>Edição Censo 2025.</b> Fonte-base: Censo INEP 2025 (publicado em 26/11/2026; processado em {DATA_EDICAO}), "
      f"ENADE/CPC 2023, IBGE {G['pop_ano']}, CNES, Farmácia Popular, Observatório Nacional.")
troca("Apresentado ao XII Encontro Nacional de Coordenadores de Cursos de Farmácia — Brasília/DF, 23–24 jul 2026</p>",
      f"<b>Edição Censo 2025</b> — microdados do INEP publicados em 26/11/2026, processados em {DATA_EDICAO}. "
      "A edição anterior (Censo 2024) foi apresentada ao XII ENCCF, Brasília/DF, 23–24 jul 2026.</p>")
troca('<div style="margin-top:26px"><span class="eyebrow">Indicadores-chave</span></div>',
      f'<div class="note" style="margin-top:20px"><b>Leia antes de comparar.</b> Vagas, cursos, instituições, '
      f'municípios e polos contam só a oferta <b>em atividade</b>; {n(G["vagas_em_extincao"])} vagas EaD em cursos em '
      'extinção ficam fora. <b>Vagas de 2024 e de 2025 não são comparáveis</b>: o Censo 2024 não informava a situação '
      'do curso nem o semipresencial. A EaD de Farmácia foi encerrada em 2025; não cresceu. Esta edição também '
      f'<b>corrige</b> o percentual de vagas sem avaliação (era informado 90,6%; pelo critério correto, '
      f'{d(G24["pct_vagas_sem_avaliacao"])}% em 2024 e {SEM}% em 2025). '
      f'{DEF_POLO} '
      '<a href="edicoes/censo-2024/index.html">Abrir a edição Censo 2024, preservada</a>.</div>\n\n'
      ' <div style="margin-top:26px"><span class="eyebrow">Indicadores-chave</span></div>')
troca('<p class="lead" style="margin-bottom:12px">A formação cresceu em ritmo acelerado e concentrado. O retrato síntese, em números observados:</p>',
      '<p class="lead" style="margin-bottom:12px">Situação cadastral dos registros de curso no e-MEC (fonte sem atualização nesta edição):</p>')
troca('<div class="src">Fonte: e-MEC jun/2026; IBGE. Dado observado.</div>',
      '<div class="src">Fonte: e-MEC jun/2026. Dado observado.</div>')
troca("<span>projeções de demanda</span>", "<span>projeções de inscritos no CRF-GO</span>")

# ── dashboard ────────────────────────────────────────────────────────────────
troca('<option value="">Todas</option><option>Presencial</option><option>EaD</option>',
      '<option value="">Todas</option><option>Presencial</option><option>Semipresencial</option>')
troca("<label>Situação</label>", "<label>Situação (e-MEC)</label>")
troca("<option>Com avaliação</option><option>Sem avaliação</option>",
      "<option>Com avaliação</option><option>Sem avaliação</option>")

# ── mapa ─────────────────────────────────────────────────────────────────────
troca("A camada de concentração mostra o achado central: Goiânia detém 47,7% da oferta presencial; 171 municípios são desertos formativos.",
      f"Goiânia detém {d(G['goiania_pct'])}% das vagas presenciais; {G['municipios_presencial']} municípios têm curso "
      f"presencial, {SO_POLO} só polo semipresencial, {G['municipios_so_extincao']} só oferta em extinção e "
      f"{G['desertos_registro']} nenhum registro. São {DES} municípios sem oferta ativa (desertos).")
troca("""<span><i style="background:#c8791f"></i>Oferta com vagas novas</span>
       <span><i style="background:#caa24a"></i>Curso ativo, sem vagas novas no ciclo</span>
       <span><i style="background:#d8dee7"></i>Deserto formativo</span>""",
      """<span><i style="background:#c8791f"></i>Curso presencial</span>
       <span><i style="background:#7fa392"></i>Só polo semipresencial</span>
       <span><i style="background:#c9a9a6"></i>Só oferta em extinção</span>
       <span><i style="background:#d8dee7"></i>Sem registro</span>""")
troca("Camada de dados: Censo INEP 2024 (microdado por município, Observatório Nacional).",
      "Camada de dados: Censo INEP 2025 (microdado por município).")
troca("   if(m&&m.vagas>0)return C.alto;\n   if(m)return C.gold2;\n   return '#d8dee7';",
      "   if(m&&m.vagas>0)return C.alto;\n   if(m&&m.ativo)return '#7fa392';\n   if(m)return '#c9a9a6';\n   return '#d8dee7';")
troca("   if(m)return C.baixo;\n   return '#e3e8ef';", "   if(m&&m.ativo)return C.baixo;\n   return '#e3e8ef';")
troca("const modal = m.vagas_ead>0 && m.vagas_presencial>0 ? 'Presencial e EaD' : (m.vagas_presencial>0 ? 'Presencial' : 'Sem vagas novas neste ciclo (curso ativo)');",
      "const modal = m.presencial ? (m.polo_ativo ? 'Presencial e polo semipresencial' : 'Presencial') : (m.ativo ? 'Só polo semipresencial' : 'Só oferta em extinção (deserto de oferta ativa)');")
troca('<div class="row"><span>Vagas (Censo INEP 2024)</span>', '<div class="row"><span>Vagas presenciais (Censo 2025)</span>')
troca('<div class="row"><span>Cursos / IES</span><b>${m.n_cursos} / ${m.n_ies}</b></div>',
      '<div class="row"><span>Cursos / IES ativos</span><b>${m.n_cursos} / ${m.n_ies}</b></div>\n   <div class="row"><span>Registros em extinção</span><b>${m.n_cursos_extincao}</b></div>')
troca('<div class="row"><span>Oferta de curso</span><b>Sem oferta declarada</b></div>',
      '<div class="row"><span>Oferta de curso</span><b>Nenhum registro</b></div>')
troca("bindTooltip('Goiânia — 47,7% da oferta presencial')",
      f"bindTooltip('Goiânia — {d(G['goiania_pct'])}% das vagas presenciais')")

# ── indices e cruzamentos ───────────────────────────────────────────────────
troca("Treze índices construídos a partir de dados reais.",
      "Treze índices construídos a partir de dados reais (três sem valor nesta edição).")
troca("Vagas, cursos e IES por município e por região de saúde", "Vagas, cursos e IES ativos por município e por região de saúde")

# ── modulos ──────────────────────────────────────────────────────────────────
troca('<div class="card findcard"><b>Expansão concentrada.</b> 8.887 vagas anuais (Censo INEP 2024), 47,7% da oferta presencial em Goiânia; 171 dos 246 municípios sem oferta.</div>',
      f'<div class="card findcard"><b>Oferta concentrada.</b> {NV} vagas anuais ativas (Censo INEP 2025), {d(G["goiania_pct"])}% das presenciais em Goiânia; {DES} dos 246 municípios sem oferta ativa.</div>')
troca('<div class="card findcard"><b>Verificação frágil.</b> 90,6% das vagas operam sem ciclo ENADE 2023 concluído (IVQ=0,09).</div>',
      f'<div class="card findcard"><b>Avaliação incompleta.</b> {SEM}% das vagas em cursos sem resultado no ENADE 2023, inclusive todas as semipresenciais.</div>')
troca('<div class="card findcard"><b>Saturação moderada.</b> Oferta anual ~2,6× o contingente em atividade (3.408, CNES).</div>',
      f'<div class="card findcard"><b>Saturação moderada.</b> Oferta anual ~{RAZAO_CNES}× o contingente em atividade ({n(CNES)}, CNES mai/2026).</div>')
troca('101 registros no e-MEC: 53 ativos, 34 em extinção, 14 extintos (situação cadastral, não coberta pelo Censo INEP). A oferta é majoritariamente privada (93,1% das vagas, Censo INEP 2024) e presencial (81,5% das vagas, Censo INEP 2024).',
      f'101 registros no e-MEC (jun/2026): 53 ativos, 34 em extinção, 14 extintos. No Censo 2025, a oferta ativa é majoritariamente privada ({PCT(PRIV, VT)}% das vagas) e presencial ({PCT(VP, VT)}%).')
troca("<h4>Cursos por situação</h4>", "<h4>Registros e-MEC por situação</h4>")
troca("Goiás fica abaixo da média nacional em CC, IDD e CPC (ENADE 2023). A maior parte da oferta sequer concluiu ciclo avaliativo.",
      f"Goiás fica abaixo da média nacional em Conceito ENADE, IDD e CPC (ciclo 2023, sem edição nova). {SEM}% das vagas de 2025 estão em cursos sem resultado.")
troca("<h4>Vagas com e sem ciclo avaliativo</h4>", "<h4>Vagas com e sem resultado no ENADE 2023</h4>")
troca("Série de autorizações por ano:", "Fonte sem atualização nesta edição. Série de autorizações por ano:")
troca("Goiás tem 119,7 vagas por 100 mil habitantes — 0,36 desvio-padrão abaixo da média das 27 UFs (164,2) e abaixo da média ponderada nacional (195,4). 13º maior do país.",
      f"Goiás tem {d(G['densidade'])} vagas ativas por 100 mil habitantes — {d(G['densidade_z'], 2)} desvio-padrão acima da média das 27 UFs ({d(BR['densidade_media_uf'])}) e acima da densidade nacional ({d(BR['densidade'])}). {R['vagas_por_100k']['posicao']}º maior do país. A subida vem do encerramento da EaD no país, não de expansão no estado.")
troca("Censo INEP 2024/IBGE 2025. Observado.</div></div>\n</section>\n<section id=\"sus\"",
      f"Censo INEP 2025/IBGE {G['pop_ano']}. Observado.</div></div>\n</section>\n<section id=\"sus\"")
troca("A Farmácia Popular alcança 205 municípios.", f"A Farmácia Popular alcança {G['municipios_fp']} municípios.")
troca('<div class="v">205</div><div class="k">Municípios com Farmácia Popular</div><div class="src">Observatório Nacional, extração 27/06/2026 · observado</div>',
      f'<div class="v">{G["municipios_fp"]}</div><div class="k">Municípios com Farmácia Popular</div><div class="src">Ministério da Saúde, out/2026 · observado</div>')
troca("Censo INEP 2024/IBGE 2025 — mediana regional. Observado.",
      f"Censo INEP 2025/IBGE {G['pop_ano']} — densidade agregada de cada região. Observado.")

# ── livro, biblioteca ───────────────────────────────────────────────────────
troca("A obra completa (67 páginas, edição revisada com base no Censo INEP 2024 — ",
      f"A obra completa ({PAGINAS} páginas, edição com base no Censo INEP 2025 — ")
troca('<div class="card findcard"><b>Concentração.</b> 47,7% da oferta presencial em um único município (Goiânia); HHI=0,062 (mercado pulverizado).</div>',
      f'<div class="card findcard"><b>Concentração.</b> {d(G["goiania_pct"])}% das vagas presenciais em um único município (Goiânia); HHI={d(G["HHI"], 3)} (mercado pulverizado).</div>')
troca('<div class="card findcard"><b>Vácuo avaliativo.</b> 90,6% das vagas sem ciclo ENADE 2023 concluído.</div>',
      f'<div class="card findcard"><b>Avaliação.</b> {SEM}% das vagas sem resultado no ENADE 2023.</div>')
troca('<div class="card findcard"><b>Dependência privada.</b> 93,1% das vagas em IES privadas (Censo INEP 2024).</div>',
      f'<div class="card findcard"><b>Dependência privada.</b> {PCT(PRIV, VT)}% das vagas em IES privadas (Censo INEP 2025).</div>')
troca('<div class="card findcard"><b>Saturação.</b> 8.887 vagas/ano vs 3.408 farmacêuticos em atividade.</div>',
      f'<div class="card findcard"><b>Saturação.</b> {NV} vagas/ano vs {n(CNES)} farmacêuticos em atividade.</div>')
troca("IBGE (Censo 2022/estimativa 2025), Censo da Educação Superior 2024 e ENADE/CPC 2023 (INEP, via Observatório Nacional da Formação Farmacêutica, extração 27/06/2026).",
      f"IBGE (Censo 2022/estimativa {G['pop_ano']}), Censo da Educação Superior 2025 (publicado em 26/11/2026, processado em {DATA_EDICAO}) e ENADE/CPC 2023 (INEP), com as definições do Observatório Nacional da Formação Farmacêutica. Capacidade conta só a oferta em atividade; matrículas, ingressantes e concluintes são todos contados. {DEF_POLO}")
troca("<span>67 páginas · diagnóstico, benchmark e proposições</span>",
      f"<span>{PAGINAS} páginas · edição Censo 2025</span>")
troca("<span>incluído no PDF (p. 5)</span>", f"<span>incluído no PDF (p. {P_RESUMO})</span>")

# ── apresentacao ─────────────────────────────────────────────────────────────
troca("Autor: Farm. Dr. Edson Sidião de Souza Júnior · XII ENCCF, Brasília 2026</p></div>",
      "Autor: Farm. Dr. Edson Sidião de Souza Júnior · Edição Censo 2025</p></div>")
troca('<h2>8.887 vagas anuais. E mal distribuídas.</h2><p>67 IES formam, a cada ano, mais do que o dobro do estoque de farmacêuticos em atividade no estado.</p>',
      f'<h2>{NV} vagas anuais. E mal distribuídas.</h2><p>{G["ies_com_vaga"]} instituições com vagas; a oferta anual é {RAZAO_CNES} vezes o contingente de farmacêuticos em atividade no estado.</p>')
troca('<div class="big">47,7%</div><p>da oferta presencial está em um único município — Goiânia. 171 dos 246 municípios são desertos formativos.</p>',
      f'<div class="big">{d(G["goiania_pct"])}%</div><p>das vagas presenciais estão em um único município — Goiânia. {DES} dos 246 municípios não têm oferta ativa.</p>')
troca('<div class="big">90,6%</div><p>das vagas operam sem ciclo ENADE 2023 concluído. A expansão corre à frente da qualidade aferida.</p>',
      f'<div class="big">{SEM}%</div><p>das vagas estão em cursos sem resultado no ENADE 2023 — inclusive todas as semipresenciais.</p>')
troca('<div class="big">2,6×</div><p>A oferta anual de vagas supera em mais de duas vezes e meia o contingente de farmacêuticos em atividade registrado no CNES (3.408).</p>',
      f'<div class="big">{RAZAO_CNES}×</div><p>A oferta anual de vagas é {RAZAO_CNES} vezes o contingente de farmacêuticos em atividade registrado no CNES ({n(CNES)}).</p>')
troca("<h2>Densidade: 13ª do país</h2>", f"<h2>Densidade: {R['vagas_por_100k']['posicao']}ª do país</h2>")

# ── graficos do dashboard ────────────────────────────────────────────────────
troca("{id:'d_sit',t:'Cursos por situação',", "{id:'d_sit',t:'Registros e-MEC por situação',")
troca("src:'Censo INEP 2024 · observado',k:'modal'", "src:'Censo INEP 2025 · cursos ativos',k:'modal'")
troca("src:'Censo INEP 2024 · observado (oferta presencial) · detalhe EaD a integrar'", "src:'Censo INEP 2025 · vagas presenciais ativas'")
troca("src:'Censo INEP 2024 · observado · agregado estadual'", "src:'Censo INEP 2025 · vagas presenciais ativas'")
troca("src:'Censo INEP 2024/IBGE 2025 · observado'", f"src:'Censo INEP 2025/IBGE {G['pop_ano']} · observado'", 2)
troca("src:'Censo INEP 2024 · observado',k:'setor'", "src:'Censo INEP 2025 · vagas ativas',k:'setor'")
troca("src:'Censo INEP 2024 · observado',k:'presemi'", "src:'Censo INEP 2025 · 246 municípios',k:'presemi'")
troca("src:'Censo INEP 2024 · observado',k:'cursosmod'", "src:'Censo INEP 2025 · cursos ativos',k:'cursosmod'")
troca("{id:'d_aval',t:'Vagas sem avaliação',src:'INEP/ENADE 2023 · observado'",
      "{id:'d_aval',t:'Vagas sem resultado no ENADE 2023',src:'Censo INEP 2025 + ENADE 2023'")
troca("src:'Censo INEP 2024 · observado',k:'conc'", "src:'Censo INEP 2025 · vagas presenciais ativas',k:'conc'")
troca("src:'Censo INEP 2024 · observado',k:'docente'", "src:'CPC/ENADE 2023 · cursos avaliados',k:'docente'")
troca("{id:'d_perfil',t:'Perfil discente',src:'ENADE 2023 · observado'",
      "{id:'d_perfil',t:'Perfil dos ingressantes e turno',src:'Censo INEP 2025 · polos suprimidos pelo INEP'")
troca("doughnut('d_presemi',DATA.cobertura_municipal.labels,DATA.cobertura_municipal.valores,[C.baixo,C.crit]);",
      "doughnut('d_presemi',DATA.cobertura_municipal.labels,DATA.cobertura_municipal.valores,[C.baixo,'#7fa392','#c9a9a6','#d8dee7']);")

# filtros: numeros vindos de DATA.filtros (antes havia contagens fixas no codigo)
ini = html.index(" let vagas=DATA.kpis[1].v, cursos=DATA.kpis[0].v, label='Oferta total';")
fim = html.index(" let sitN={'Ativos':53")
html = html[:ini] + """ const F=DATA.filtros;let vagas=F.vagas, cursos=F.cursos, label='Oferta ativa';
 if(m){vagas=F[m].vagas;cursos=F[m].cursos;label=m;}
 if(se){vagas=F[se].vagas;cursos=F[se].cursos;label='Setor '+se.toLowerCase();}
 if(av){vagas=F[av].vagas;cursos='—';label=av==='Com avaliação'?'Com resultado no ENADE':'Sem resultado no ENADE';}
""" + html[fim:]
troca("const pct=(vagas/DATA.kpis[1].v*100);", "const pct=(vagas/DATA.filtros.vagas*100);")
troca("<div class=\"l\">do total de vagas</div>", "<div class=\"l\">das vagas ativas</div>")
troca("<div class=\"l\">${s?('Cursos — '+s):'Cursos'}</div>", "<div class=\"l\">${s?('Registros e-MEC — '+s):'Cursos ativos'}</div>")
troca("'CRF-GO_Formacao_Farmaceutica_GO.pdf'", "'CRF-GO_Formacao_Farmaceutica_GO_Censo2025.pdf'")
troca("'CRF-GO_base_dados.xlsx'", "'CRF-GO_base_dados_censo2025.xlsx'")


# ── planilha ─────────────────────────────────────────────────────────────────
def planilha():
    wb = openpyxl.Workbook()
    leia = wb.active
    leia.title = "LEIA-ME"
    for linha in [
        "Observatório da Formação Farmacêutica em Goiás — base de dados, edição Censo 2025",
        "",
        f"Fonte-base: Censo da Educação Superior 2025 (INEP; publicado em 26/11/2026, processado em {DATA_EDICAO}); "
        "ENADE/CPC 2023; IBGE; CNES mai/2026; Farmácia Popular; e-MEC jun/2026; CRF-GO.",
        "Vagas, cursos, IES, municípios e polos: só oferta em atividade. Matrículas, ingressantes e concluintes: todos.",
        DEF_POLO,
        "Vagas de 2024 e 2025 NÃO são comparáveis (o Censo 2024 não informava a situação do curso nem o semipresencial).",
        "Autor: Farm. Dr. Edson Sidião de Souza Júnior — CRF-GO · GT de Ensino.",
    ]:
        leia.append([linha])
    leia.column_dimensions["A"].width = 120
    for c in leia["A"]:
        c.alignment = Alignment(wrap_text=True, vertical="top")
    leia["A1"].font = Font(bold=True)

    def aba(nome, linhas, larguras):
        ws = wb.create_sheet(nome)
        for linha in linhas:
            ws.append(linha)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor="16304F")
        for i, w in enumerate(larguras):
            ws.column_dimensions[openpyxl.utils.get_column_letter(i + 1)].width = w
        ws.freeze_panes = "A2"

    D = DATA
    aba("Resumo", [["Indicador", "Valor", "Tipo", "Fonte"]] +
        [[k["k"] + (f" ({k['suf']})" if k["suf"] else ""), k["v"], k["t"], k["fonte"]] for k in D["kpis"]],
        [48, 12, 12, 40])
    aba("Censo_2024_x_2025", [["Indicador", "Censo 2024", "Censo 2025"],
        ["Vagas (2024: todas; 2025: ativas) — não comparáveis", G24["vagas_total"], VT],
        ["Vagas presenciais", G24["vagas"]["presencial"], VP], ["Vagas EaD", G24["vagas"]["ead"], 0],
        ["Vagas semipresenciais", None, VS], ["Vagas em cursos em extinção", None, G["vagas_em_extincao"]],
        ["Municípios com curso presencial", G24["municipios_presencial"], G["municipios_presencial"]],
        ["Municípios com algum registro", G24["municipios_registro"], G["municipios_registro"]],
        ["Matrículas", G24["matriculas"], G["matriculas"]], ["Ingressantes", G24["ingressos"], G["ingressos"]],
        ["Concluintes", G24["concluintes"], G["concluintes"]],
        ["% vagas sem resultado no ENADE 2023", G24["pct_vagas_sem_avaliacao"], G["pct_vagas_sem_avaliacao"]]],
        [54, 14, 14])
    aba("Vagas_modalidade", [["Modalidade", "Vagas ativas", "Cursos ativos", "Vagas em extinção"]] +
        [[m.capitalize(), G["vagas"][m], G["cursos"][m], G["vagas_em_extincao_por_modalidade"][m]]
         for m in ("presencial", "semipresencial", "ead")], [16, 14, 14, 18])
    aba("Setor", [["Setor", "Vagas ativas"]] + [list(x) for x in zip(D["setor"]["labels"], D["setor"]["valores"])], [14, 14])
    aba("IES_vagas_presenciais", [["IES", "Vagas", "Categoria"]] +
        [[nome_ies(x["nome"]), x["vagas"], x["categoria"]] for x in N["ranking_ies"]], [55, 10, 20])
    aba("Municipios", [["Código IBGE", "Município", "Região de saúde", "Vagas presenciais", "Cursos ativos",
                        "IES ativas", "Registros em extinção", "Matrículas", "Ingressos", "Concluintes"]] +
        [[int(c), m["nome"], D["municipio_regiao"][c]["regiao"], m["vagas"], m["n_cursos"], m["n_ies"],
          m["n_cursos_extincao"], m["matriculas"], m["ingressos"], m["concluintes"]]
         for c, m in D["municipios_detalhe"].items()], [13, 32, 18, 17, 13, 11, 21, 11, 10, 12])
    aba("Regioes_saude", [["Região", "Macrorregião", "Municípios", "Com oferta ativa", "Com presencial",
                           "Vagas presenciais", "Matrículas"]] +
        [[k, r["macrorregiao"], r["municipios_total"], r["municipios_oferta"], r["municipios_presencial"],
          r["vagas"], r["matriculas"]] for k, r in D["regioes_saude"]["por_regiao"].items()],
        [18, 16, 12, 16, 15, 17, 11])
    aba("Qualidade_GOxBR", [["Indicador (ciclo 2023)", "Goiás", "Brasil"]] +
        [list(x) for x in zip(D["qualidade"]["labels"], D["qualidade"]["go"], D["qualidade"]["br"])], [24, 10, 10])
    aba("UFs", [["UF", "Vagas ativas", "Presenciais", "Semipresenciais", "População", "Vagas/100 mil", "ICT", "IAF",
                 "ICON", "ICT (qualquer registro)", "ICON (qualquer registro)", "IAF (qualquer registro)",
                 "IAF (vagas avaliadas)"]] +
        [[u, x["vagas_total"], x["vagas_presencial"], x["vagas_semipresencial"], x["populacao"], x["vagas_por_100k"],
          x["ICT"], x["IAF"], x["ICON"], x["ICT_registro"], x["ICON_registro"], x["IAF_registro"], x["IAF_vagas"]] for u, x in U.items()],
        [6, 13, 12, 15, 12, 14, 8, 8, 8, 23, 24, 23, 21])
    aba("Concentracao", [["Métrica (vagas presenciais ativas)", "Valor"], ["HHI (0–10.000)", D["concentracao"]["hhi"]],
        ["CR2 (%)", D["concentracao"]["cr2"]], ["CR10 (%)", D["concentracao"]["cr10"]],
        ["Goiânia (%)", D["concentracao"]["goiania"]]], [36, 10])
    aba("Indices", [["Índice", "Valor", "Fórmula", "Limitações"]] +
        [[x["nome"], x["valor_txt"], x["formula"], x["limitacoes"]] for x in D["indices"]], [42, 17, 70, 90])
    aba("Registros_eMEC", [["Situação (e-MEC jun/2026)", "Registros"]] +
        [list(x) for x in zip(D["situacao"]["labels"], D["situacao"]["valores"])], [28, 12])
    aba("Serie_demografica", [["Ano", "Inscritos", "Tipo"]] +
        [list(x) for x in zip(D["serie"]["anos"], D["serie"]["inscritos"], D["serie"]["tipos"])], [10, 12, 12])
    c = D["cenarios"]
    aba("Cenarios_2050", [["Ano", "Contido", "Tendencial", "Expansionista", "Tipo"]] +
        [[a, c["contido"][i], c["tendencial"][i], c["expansionista"][i], "observado" if i == 0 else "projeção"]
         for i, a in enumerate(c["anos"])], [10, 12, 12, 14, 12])
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue(), len(wb.sheetnames)


xlsx, abas = planilha()
troca("<span>11 abas · dados observados e fontes</span>", f"<span>{abas} abas · dados observados e fontes</span>")

html = html.replace("@@DATA@@", json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/"))
html = html.replace("@@PDF@@", base64.b64encode(PDF).decode("ascii"))
html = html.replace("@@XLSX@@", base64.b64encode(xlsx).decode("ascii"))
(RAIZ / "index.html").write_text(html, encoding="utf-8", newline="")
print(f"[OK] index.html ({len(html):,} caracteres); PDF {PAGINAS} pag., resumo na p. {P_RESUMO}; planilha {abas} abas")
