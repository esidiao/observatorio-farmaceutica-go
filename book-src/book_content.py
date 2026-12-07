# -*- coding: utf-8 -*-
"""Conteudo do livro (paginas 2-N), edicao Censo da Educacao Superior 2025.
Tipos de bloco: part, chap, h2, p, li, table(+titulo+nota), stat4, quote, figure.
Os numeros vem de book_numeros.py; edite o texto aqui e os dados em dados_go.py.
"""
from book_numeros import *  # noqa: F401,F403
from book_numeros import P as PCT

B = []

def PART(title, desc):
    B.append(('part', title, desc))

def CHAP(num, title):
    B.append(('chap', num, title))

def H2(t):
    B.append(('h2', t))

def P(t):
    B.append(('p', t))

def LI(t):
    B.append(('li', t))

def STAT4(items):
    B.append(('stat4', items))

def TABLE(title, rows, note=None, widths=None):
    B.append(('table', title, rows, note, widths))

def QUOTE(t):
    B.append(('quote', t))

def FIGURE(path, caption, width_mm=140):
    B.append(('figure', path, caption, width_mm))

# ================= FICHA TÉCNICA =================
CHAP(None, 'Ficha técnica')
P('Título: Formação Farmacêutica em Goiás — diagnóstico situacional, evidências e proposições para a nova DCN.')
P('Autoria institucional: Grupo Técnico de Ensino do Conselho Regional de Farmácia do Estado de Goiás (CRF-GO).')
P('Autor: Farmacêutico Dr. Edson Sidião de Souza Júnior — GT de Ensino do CRF-GO.')
P('Natureza: estudo técnico-científico de base documental e quantitativa, com auditoria metodológica integrada.')
P(f'Base de dados primária (edição Censo 2025): Censo da Educação Superior 2025 ({EXTRACAO}) e microdados ENADE/CPC 2023 (INEP/MEC): {G["ies_ativas"]} instituições de ensino superior (IES) com oferta ativa de Farmácia em Goiás ({G["ies_registro"]} com algum registro) e {BR["n_ies_ativas"]} no Brasil.')
P('Fontes secundárias: e-MEC (situação cadastral e recorte setorial, jun/2026), IBGE, INEP, IPEA, CFF, CRF-GO, SES-GO/CIB-GO, ANS, Ministério da Saúde, SBVC/Cognatis, FIP, ACPE/AACP e literatura indexada.')
P('Princípio metodológico: nenhum dado foi fabricado. Distinguem-se, em todo o texto, fato observado, estimativa, projeção e recomendação. Lacunas são assinaladas com o método de obtenção.')
P(f'Cidade / ano: Goiânia, Goiás — 2026. Edição original fechada em 25/06/2026 (base e-MEC); revisão de 09/07/2026 (Censo da Educação Superior 2024); esta edição, de {DATA_EDICAO}, atualiza o diagnóstico para o Censo da Educação Superior 2025.')
QUOTE('"Sob o novo marco, a Farmácia deixa de admitir oferta integralmente a distância. A questão não é a modalidade em si, mas assegurar qualidade prática verificável, núcleo clínico forte e compromisso com o SUS — no presencial e no semipresencial."')

# ================= NOTA DESTA EDIÇÃO =================
CHAP(None, 'Nota desta edição: Censo 2025')
P(f'Esta edição substitui o Censo da Educação Superior 2024 pelo de 2025 ({EXTRACAO}). Os números da revisão de 09/07/2026 foram antes reproduzidos a partir dos microdados de 2024, com o mesmo código; aquela revisão permanece disponível, sem alteração. As alterações de texto aguardam aprovação do autor e do GT de Ensino.')
H2('Três regras que o Censo 2025 exige')
LI('<b>Situação do curso.</b> Vagas, cursos, instituições, municípios e polos contam só a oferta em atividade; a extinta ou em extinção é informada à parte. Estudantes são todos contados.')
LI('<b>Semipresencial.</b> É categoria própria (Decreto nº 12.456/2025), não somada à EaD. Polo é o local de oferta com registro de aluno (Cap. 2).')
LI('<b>Comparação.</b> Vagas de 2024 e de 2025 <b>não são comparáveis</b>: o Censo 2024 não informava a situação do curso nem registrava o semipresencial. A EaD de Farmácia foi encerrada em 2025; não cresceu.')
H2('Correções em relação à revisão de julho de 2026')
LI(f'<b>Avaliação.</b> Os "90,6% das vagas sem ciclo ENADE 2023" dividiam concluintes participantes do exame ({G["participantes_enade"]} pessoas) por vagas. Pelas vagas dos cursos com resultado, o percentual sem avaliação era de {d(G24["pct_vagas_sem_avaliacao"])}% em 2024 e é de {SEM}% em 2025.')
LI(f'<b>Municípios.</b> Os "75 com oferta presencial" incluíam polos EaD; com curso presencial eram {G24["municipios_presencial"]}.')
LI(f'<b>Setor.</b> Os "6,9% em rede pública" eram a parcela das vagas presenciais; sobre o total, eram {PCT(G24["publico_vagas"], G24["vagas_total"])}%.')
LI(f'<b>Instituições.</b> "67 IES" incluía as presentes só por polo; "1.281 IES no Brasil" contava a mesma instituição em cada estado (eram {BR24["n_ies"]}).')
LI('<b>Perfil discente.</b> Vinha do Censo, e não do questionário do ENADE.')
LI('<b>IAF.</b> O índice nacional usa os mesmos participantes no lugar das vagas avaliadas; essa parcela da fórmula é mantida até a revisão na origem, com o valor alternativo ao lado (Cap. 10).')

# ================= SUMÁRIO EXECUTIVO =================
CHAP(None, 'Sumário executivo')
P('Este resumo reúne os números e as conclusões essenciais do estudo, para leitura prévia por gestores e participantes do debate sobre a nova DCN.')
P('Goiás dispõe de uma oferta expressiva de cursos de Farmácia, concentrada na capital, majoritariamente privada e predominantemente presencial. A comparação com o Brasil, sobre a mesma base do Censo da Educação Superior usada nas 27 unidades da federação, mostra um estado com densidade de vagas acima da nacional, qualidade aferida abaixo da média e uma parte da oferta — inclusive toda a semipresencial — ainda sem avaliação.')
STAT4([n(G['ies_ativas']), 'IES com oferta ativa de Farmácia', n(VT), 'vagas anuais em cursos ativos'])
STAT4([d(G['goiania_pct']) + '%', 'das vagas presenciais em Goiânia', SEM + '%', 'das vagas sem resultado no ENADE 2023'])
H2('Principais achados')
LI(f'A EaD deixou de ser capacidade. São {n(VT)} vagas anuais em cursos ativos: {n(VP)} ({PCT(VP, VT)}%) presenciais e {n(VS)} ({PCT(VS, VT)}%) semipresenciais; nenhuma a distância. Outras {n(G["vagas_em_extincao"])} vagas EaD constam em cursos em extinção. No Brasil, são {n(BR["vagas_total"])} vagas ativas ({n(BR["vagas_presencial"])} presenciais, {n(BR["vagas_semipresencial"])} semipresenciais, nenhuma EaD) e {n(BR["vagas_em_extincao"])} em extinção (Cap. 4 e 5).')
LI(f'A concentração geográfica é alta. Há curso presencial em {G["municipios_presencial"]} dos 246 municípios, e Goiânia detém {d(G["goiania_pct"])}% das vagas presenciais. Outros {SO_POLO} municípios têm apenas polo semipresencial; {DES} não têm oferta ativa (Cap. 8).')
LI(f'A avaliação não alcança toda a oferta. Das {n(VT)} vagas, {n(G["vagas_sem_avaliacao"])} ({SEM}%) estão em cursos sem resultado no ENADE 2023, entre elas todas as semipresenciais (Cap. 6).')
LI(f'Densidade acima da nacional, qualidade abaixo. Goiás tem {d(G["densidade"])} vagas por 100 mil habitantes contra {d(BR["densidade"])} no Brasil ({R["vagas_por_100k"]["posicao"]}º lugar), com Conceito ENADE médio de {d(UGO["CC"], 2)} (Brasil: {d(BR["CC"], 2)}) e IDD de {d(UGO["IDD"], 2)} (Brasil: {d(BR["IDD"], 2)}) — Cap. 10.')
LI(f'Há descompasso com o SUS. A Farmácia Popular alcança {G["municipios_fp"]} dos 246 municípios, enquanto a formação ativa está em {G["municipios_ativos"]} e as vagas presenciais se concentram na região de saúde Central ({PCT(REG["Central"]["vagas"], VP)}%) (Cap. 11).')
P(f'Recomendação central. Sob o novo marco regulatório, a Farmácia já não admite oferta integralmente a distância: resta o presencial e o semipresencial. O encaminhamento, portanto, não está em vetar modalidades, e sim em assegurar, em qualquer formato, três condições: carga prática verificável, núcleo clínico consistente e vínculo efetivo com o SUS — com prioridade regulatória para avaliar a oferta semipresencial e os demais cursos ainda sem resultado ({SEM}% das vagas). Em paralelo, recomenda-se que o CRF-GO assuma o monitoramento permanente da formação no estado, com painel de indicadores atualizado anualmente. As proposições correspondentes, em linguagem de minuta, constam do Anexo I.')
P(f'Reservas de método. As vagas referem-se à capacidade declarada ao Censo da Educação Superior 2025, não a matrículas. Em Goiás, o Censo registrou {n(G["matriculas"])} matrículas ({n(MM["ead"])} delas em cursos EaD, hoje em extinção) e {n(G["concluintes"])} concluintes ({d(G["pct_taxa_conclusao"])}% das matrículas). A densidade municipal de farmacêuticos em atividade (CNES) por estabelecimento e a empregabilidade dos egressos (RAIS) permanecem pendentes de extração; o total estadual em atividade consta do Cap. 9 (CNES, mai/2026: {n(CNES)} profissionais; {d(CNES / POP_IBGE_2022 * 1000, 2)} por mil habitantes). Uma nota de proveniência completa consta do Capítulo 2.')

# ================= APRESENTAÇÃO =================
CHAP(None, 'Apresentação')
P('A formação de farmacêuticos em Goiás está dimensionada e orientada para as necessidades de saúde do estado? Foi essa a pergunta que orientou o trabalho do Grupo Técnico de Ensino do CRF-GO.')
P('A primeira edição deste estudo (fechada em 25/06/2026) respondeu a essa pergunta com base na Consulta Pública Avançada do e-MEC — um cadastro regulatório em tempo real, cuja unidade de análise é o curso e sua situação cadastral. A revisão de julho substituiu a base e-MEC pelo Censo da Educação Superior 2024 e pelo ENADE/CPC 2023, comparáveis às demais 26 unidades da federação. Esta edição atualiza o diagnóstico para o Censo 2025, preservando os dados que não dependem dessa base: o contexto territorial e demográfico (Cap. 3), a demografia profissional via CNES/CRF-GO (Cap. 9 e 13), o debate internacional (Cap. 12) e o marco legal (Cap. 14).')
P('O documento parte de um diagnóstico da oferta — quantas instituições existem, com quantas vagas, em que modalidade e com qual qualidade aferida — e avança para a comparação com o Brasil, a distribuição geográfica por região de saúde, a demografia da categoria e o cruzamento com a rede de assistência farmacêutica do SUS. Os indicadores oficiais de qualidade, inclusive o valor agregado dos cursos (IDD) e o Conceito Preliminar de Curso (CPC), foram extraídos das bases do INEP.')
P('O momento da publicação não é casual. O país revê as Diretrizes Curriculares Nacionais do curso de Farmácia e reconstrói o marco da educação a distância, e Goiás, por combinar oferta expressiva e forte dependência do SUS, reúne condições para contribuir com esse debate a partir de evidências. Soma-se a isso a atribuição legal do conselho de zelar pela qualidade do exercício profissional, que começa na formação.')
P('O estudo não emite juízo sobre instituições individuais: os números são tratados de forma agregada, com o objetivo de identificar padrões estaduais úteis à decisão pública. Onde faltou informação, registramos a lacuna e indicamos a fonte e o método para obtê-la, em vez de preenchê-la por suposição. É esse cuidado que sustenta o uso do documento como base técnica.')

PART('Parte I — A questão e o método', 'Antes de medir, é preciso enunciar o problema e declarar como ele será medido. Esta parte fixa a pergunta que organiza o livro e expõe, sem reservas, as fontes, as escolhas e os limites do método.')

CHAP('1', 'Introdução: a formação como política de saúde')
P('A formação de profissionais de saúde é, antes de tudo, uma política de saúde. Essa afirmação, que pode soar óbvia, costuma ser esquecida quando se discute ensino superior apenas pela ótica da expansão do acesso. O número, a distribuição geográfica e a qualificação dos farmacêuticos formados hoje determinam, anos depois, a capacidade concreta de um território de garantir o uso seguro e racional de medicamentos — na farmácia comunitária, no hospital, na atenção primária, na vigilância sanitária e na gestão pública.')
P('Quando a oferta formadora cresce em sintonia com a necessidade assistencial e sob controle de qualidade, o resultado é mais saúde: profissionais bem preparados, distribuídos onde a população precisa deles. Quando cresce desacoplada da necessidade e da verificação de qualidade, o resultado é outro — desperdício de recursos públicos e privados, frustração de expectativas de milhares de jovens e, no limite, risco à população que recebe um cuidado farmacêutico aquém do exigível.')
P(f'O estado oferece um caso particularmente instrutivo. É um território interiorizado, de dimensões continentais em escala regional, fortemente dependente do Sistema Único de Saúde. A leitura mais recente — o Censo da Educação Superior 2025 — mostra uma oferta majoritariamente presencial, concentrada na capital, com qualidade aferida abaixo da média nacional e {SEM}% das vagas em cursos ainda sem resultado no ENADE.')
P('A oferta de cursos em Goiás é expressiva. O que está em questão é a sua concentração na capital, a verificação de qualidade — ainda incompleta para parte das vagas — e a distância entre o que se forma e o que o SUS demanda.')
P('Cada capítulo submete essa leitura ao teste dos dados. Duas mudanças desta edição pedem atenção: o encerramento da EaD como capacidade (Cap. 4) e a correção da medida de avaliação (Cap. 6). O que sobrevive ao confronto com o dado oficial é o que pode, de fato, orientar política pública.')

CHAP('2', 'Metodologia e fontes')
P(f'Esta edição combina duas camadas de apuração. A primeira, herdada da edição original (fechada em 25/06/2026), extraiu e limpou os 101 registros de cursos de Farmácia de Goiás e os 1.592 registros nacionais da Consulta Pública Avançada do e-MEC. A segunda mede vagas, modalidade, concentração e matrículas pelo Censo da Educação Superior 2025 ({EXTRACAO}) e a qualidade pelos microdados ENADE/CPC 2023, na metodologia que o Observatório Nacional da Formação Farmacêutica aplica às 27 unidades da federação.')
P('A opção pela base censitária como referência principal decorre de três razões declaradas: (i) permite comparação direta e homogênea com as demais 26 UFs, o que o e-MEC, por si só, não assegura; (ii) mede a vaga declarada por instituição no ano-base e, a partir de 2025, a situação de cada curso; (iii) permite cruzar, pelo código do curso, a oferta com os indicadores oficiais de qualidade (ENADE, IDD, CPC). O quadro cadastral do e-MEC (101 registros) permanece identificado como tal onde aparece.')
H2('Regras de contagem do Censo 2025')
LI('Capacidade (vagas, cursos, instituições, municípios, polos): só a oferta em atividade. A que está extinta ou em extinção é informada à parte.')
LI('Pessoas (matrículas, ingressantes, concluintes, perfil): todas, inclusive as de cursos em extinção.')
LI('Modalidade: presencial, a distância e semipresencial, cada uma por si.')
LI('Recortes suprimidos pelo INEP (marcados com "-") são tratados como ausentes, nunca como zero. Nos polos, isso atinge quase todo o perfil dos estudantes.')
LI(DEF_POLO)
LI('Os índices comparativos entre estados (ICT, IAF, ICON, HHI) usam as fórmulas do Observatório Nacional sobre a oferta em atividade. O Nacional publica ICT, IAF e ICON contando municípios com qualquer registro; os dois valores aparecem no Cap. 10.')
H2('Princípios e escolhas')
P('Quatro escolhas metodológicas estruturam o trabalho. A primeira é a rastreabilidade: toda afirmação quantitativa tem fonte declarada, e nenhuma estatística é apresentada sem que se saiba de onde vem e a que ano se refere. A segunda é a disciplina diante da lacuna: sempre que uma medida exige um dado não disponível, ele é assinalado como "a extrair" ou "Dado a integrar", com a base e o método indicados. A terceira é a distinção conceitual rigorosa — em especial entre o farmacêutico inscrito no conselho, o farmacêutico em atividade (CNES) e a vaga autorizada (capacidade, não matrícula). A quarta é a natureza declarada das projeções: cenários futuros são extrapolações de premissas explícitas, jamais previsões.')
H2('Da leitura cadastral à censitária, e de 2024 a 2025')
P('Os dois quadros seguintes resumem as mudanças de base. O segundo não é uma série: vagas de 2024 e 2025 não são comparáveis.')
TABLE('Quadro 2.1 — Duas leituras de Goiás', [
 ['Indicador', 'e-MEC jun/2026 (edição original)', 'Censo INEP 2025 (esta edição)'],
 ['Vagas anuais', '19.589', f'{n(VT)} ativas ({n(VP)} presenciais + {n(VS)} semipresenciais)'],
 ['Unidade de oferta', '53 cursos ativos (101 registros)', f'{G["cursos"]["presencial"] + G["cursos"]["semipresencial"]} cursos ativos; {G["ies_com_vaga"]} IES com vagas, {G["mantenedoras"]} mantenedoras'],
 ['Municípios com oferta', '15 de 246', f'{G["municipios_ativos"]} de 246 ({G["municipios_presencial"]} com curso presencial)'],
 ['Concentração em Goiânia', '82,8% do total de vagas', f'{d(G["goiania_pct"])}% das vagas presenciais'],
 ['Modalidade dominante', 'Semipresencial (67,4%)', f'Presencial ({PCT(VP, VT)}%)'],
 ['Vagas sem avaliação', '76%', f'{SEM}%'],
], note=f'Fonte: e-MEC (Consulta Pública Avançada, 25/06/2026) e Censo da Educação Superior 2025/ENADE 2023 ({EXTRACAO}). O percentual de 76% é o publicado na edição original e não foi recalculado.')
TABLE('Quadro 2.2 — Goiás no Censo 2024 e no Censo 2025', [
 ['Indicador', 'Censo 2024', 'Censo 2025'],
 ['Vagas anuais (capacidade)', n(G24['vagas_total']), n(VT) + ' (ativas)'],
 ['• presenciais', n(G24['vagas']['presencial']), n(VP)],
 ['• a distância', n(G24['vagas']['ead']), '0'],
 ['• semipresenciais', 'não existia', n(VS)],
 ['Vagas em cursos em extinção', 'não informado', n(G['vagas_em_extincao'])],
 ['Municípios com curso presencial', n(G24['municipios_presencial']), n(G['municipios_presencial'])],
 ['Municípios com algum registro', n(G24['municipios_registro']), n(G['municipios_registro'])],
 ['Matrículas', n(G24['matriculas']), n(G['matriculas'])],
 ['Ingressantes', n(G24['ingressos']), n(G['ingressos'])],
 ['Concluintes', n(G24['concluintes']), n(G['concluintes'])],
 ['Vagas sem resultado no ENADE 2023', d(G24['pct_vagas_sem_avaliacao']) + '%', SEM + '%'],
 ['Brasil: vagas (capacidade)', n(BR24['vagas_total']), n(BR['vagas_total']) + ' (ativas)'],
], note='Vagas de 2024 e 2025 NÃO são comparáveis: o Censo 2024 não informava a situação do curso nem registrava o semipresencial. Matrículas, ingressantes e concluintes contam pessoas em todos os cursos. Fonte: INEP, Censo da Educação Superior 2024 e 2025.')
P(f'Limites de fonte, declarados de saída. O Censo atribui a vaga semipresencial (como atribuía a EaD) ao estado-sede da mantenedora, não ao polo de entrega: densidade e concentração descrevem a capacidade sediada. Matrícula é estoque de várias turmas, inclusive de cursos em extinção, e não deve ser dividida pela vaga anual como se medisse ocupação: foram {n(G["matriculas"])} matrículas e {n(G["ingressos"])} ingressantes em 2025. Detalhes adicionais (egressos, campos de prática) dependem das extrações dirigidas do Apêndice A7.')

PART('Parte II — O diagnóstico', 'A fotografia da oferta: quantas instituições formam, onde, em que modalidade, com quantas vagas e com qual qualidade verificada.')

CHAP('3', 'Goiás: território, população e saúde')
P(f'Nenhum diagnóstico sobre formação faz sentido fora do território que ele serve. Goiás tem cerca de {d(G["populacao"] / 1e6, 2)} milhões de habitantes (estimativa IBGE, {G["pop_ano"]}) distribuídos em 246 municípios, organizados pela Secretaria de Estado da Saúde (SES-GO) em 18 regiões de saúde, agrupadas em 5 macrorregiões: Centro-Oeste, Centro Norte, Centro Sudeste, Nordeste e Sudoeste. É um estado de povoamento relativamente disperso, com uma capital que polariza fortemente a economia, os serviços e — como se verá — a oferta de ensino superior.')
P('O traço estrutural mais decisivo para este estudo é a relação da população com o sistema de saúde. Em Goiás, cerca de 74% da população depende exclusivamente do SUS. A assistência pública organiza-se nas 18 regiões de saúde citadas, arranjo que define como o cuidado deve, idealmente, distribuir-se pelo território — e que este estudo usa como camada territorial de análise (Cap. 8 e 11).')
STAT4([d(G['populacao'] / 1e6, 2) + ' mi', f'habitantes (IBGE, {G["pop_ano"]})', '246', 'municípios em 18 regiões de saúde'])
P('Dessas características decorrem duas orientações que reaparecem ao longo da análise. A primeira: por ser fortemente SUS-dependente e interiorizado, Goiás demanda uma formação voltada ao cuidado clínico, à assistência farmacêutica e à atenção primária, e capilarizada para além da capital. A segunda: por já dispor de um mercado profissional volumoso — mais de 14 mil farmacêuticos inscritos no CRF-GO —, o diferencial do egresso goiano desloca-se da quantidade para a qualificação clínica e tecnológica.')
P(f'Há, ainda, um dado de saúde pública que antecipa o Capítulo 11: a rede de assistência farmacêutica goiana é ampla, com a Farmácia Popular presente em {G["municipios_fp"]} dos 246 municípios (out/2026) — bem mais capilarizada do que a oferta formadora ativa, presente em {G["municipios_ativos"]}. O contraste entre essa capilaridade assistencial e a concentração da formação será um dos eixos analíticos do estudo.')

CHAP('4', 'A oferta de formação')
P(f'No Censo da Educação Superior 2025, {G["ies_com_vaga"]} instituições, sob {G["mantenedoras"]} mantenedoras, têm vagas de Farmácia em atividade em Goiás, em {G["cursos"]["presencial"]} cursos presenciais e {G["cursos"]["semipresencial"]} semipresencial — um mercado pulverizado (HHI de {d(G["HHI"], 3)} por IES, muito abaixo do limiar de concentração de 0,25). Contando também quem atua no estado apenas por polo semipresencial, são {G["ies_ativas"]} IES com oferta ativa; {G["ies_registro"]} têm algum registro, inclusive só em cursos em extinção. O Censo passou a registrar a situação de cada curso: {G["cursos_em_extincao"]} cursos EaD sediados em Goiás constam como em extinção. O cadastro e-MEC de jun/2026, de unidade de contagem diferente, indicava em seus 101 registros 53 ativos, 34 em extinção e 14 extintos (Cap. 7).')
FIGURE('fig_situacao.png', 'Figura 4.0 — Situação cadastral dos registros e-MEC (101 registros). Fonte: e-MEC, jun/2026.', width_mm=110)
P(f'Quanto à modalidade, das {n(VT)} vagas anuais em cursos ativos, {n(VP)} ({PCT(VP, VT)}%) são presenciais e {n(VS)} ({PCT(VS, VT)}%) semipresenciais, todas estas em um único curso. Não há curso a distância em atividade. No Brasil, o semipresencial responde por {d(BR["pct_semipresencial"])}% das vagas ativas. A revisão de julho antecipava que o Censo seguinte aproximaria a leitura censitária da cadastral, em que o semipresencial era majoritário (67,4%): em Goiás, isso não ocorreu em 2025.')
STAT4([n(G['ies_com_vaga']), f'IES com vagas / {G["mantenedoras"]} mantenedoras', PCT(VP, VT) + '%', 'das vagas ativas são presenciais'])
FIGURE('fig_modalidade.png', 'Figura 4.1 — Vagas anuais em cursos ativos por modalidade. Fonte: Censo INEP 2025.', width_mm=78)
P(f'Quanto ao setor administrativo, a oferta segue majoritariamente privada: {PCT(PRIV, VT)}% das vagas ativas estão em IES privadas, contra {PCT(G["publico_vagas"], VT)}% ({n(G["publico_vagas"])} vagas, todas presenciais) em instituições públicas. Em um estado em que três de cada quatro habitantes dependem do SUS, a parcela pública ser tão pequena é um achado de política digno de registro.')
FIGURE('fig_setor.png', 'Figura 4.2 — Vagas ativas por dependência administrativa. Fonte: Censo INEP 2025.', width_mm=78)
P('O predomínio privado não é, em si, um problema — boa parte da formação em saúde no Brasil é privada e de qualidade. O ponto relevante é outro: quando a oferta pública é mínima, o controle de qualidade externo (ENADE, IDD, CPC) torna-se a principal salvaguarda do interesse público — e essa salvaguarda, como se verá no Capítulo 6, ainda não alcançou toda a oferta.')

CHAP('5', 'Vagas e concentração')
P(f'Contar instituições é necessário, mas insuficiente: uma IES de 30 vagas e outra de {n(TOP[0]["vagas"])} pesam de modo radicalmente diferente sobre o mercado. As {G["ies_com_vaga"]} IES de Goiás somam {n(VP)} vagas presenciais ativas — {n(VT)} com as semipresenciais —, distribuídas de forma desigual.')
TABLE('Quadro 5.1 — As 15 maiores IES por vagas presenciais ativas (Censo INEP 2025)',
      [['IES', 'Vagas', 'Categoria']] + [[nome_ies(x['nome']), n(x['vagas']), x['categoria']] for x in TOP[:15]],
      note=f'Fonte: Censo INEP 2025. As 15 IES listadas somam {n(SOMA15)} vagas ({PCT(SOMA15, VP)}% das presenciais); as {G["ies_com_vaga"] - 15} demais respondem por {n(VP - SOMA15)} ({PCT(VP - SOMA15, VP)}%). As {n(VS)} vagas semipresenciais, de uma única instituição, não entram neste ordenamento; somadas à sua oferta presencial, ela passaria a figurar entre as maiores.',
      widths=[0.58, 0.14, 0.28])
FIGURE('fig_ranking_ies.png', 'Figura 5.1 — As 10 maiores IES por vagas presenciais ativas. Fonte: Censo INEP 2025.', width_mm=155)
P(f'A maior IES isolada ({n(TOP[0]["vagas"])} vagas) responde por {PCT(TOP[0]["vagas"], VP)}% das vagas presenciais — concentração relevante, mas muito distante do quadro da leitura e-MEC original, que apontava dois cursos, ainda sem turma iniciada, de 5.000 vagas cada. A medida formal confirma: o índice Herfindahl-Hirschman (HHI) por IES sobre as vagas presenciais é de {d(G["HHI"], 3)} ({n(DATA["concentracao"]["hhi"])} na escala 0–10.000), as 2 maiores IES detêm {d(G["CR2"] * 100)}% (CR2) e as 10 maiores, {d(G["CR10"] * 100)}% (CR10). Os três indicadores são menores que os da leitura e-MEC (HHI 1.387; CR2 51%; CR10 72%), que media registros de curso.')
STAT4([d(G['HHI'], 3), 'HHI por IES (mercado pulverizado)', f'{d(G["CR2"] * 100)}% / {d(G["CR10"] * 100)}%', 'CR2 / CR10'])
FIGURE('fig_concentracao.png', 'Figura 5.2 — Concentração da oferta presencial: Goiânia × demais municípios, e razões CR2/CR10. Fonte: Censo INEP 2025.', width_mm=155)
P(f'Vaga não é matrícula. Em 2025, o Censo registrou em Goiás {n(G["matriculas"])} matrículas — {n(MM["presencial"])} presenciais, {n(MM["ead"])} em cursos EaD (hoje em extinção) e {n(MM["semipresencial"])} semipresenciais — e {n(G["concluintes"])} concluintes, uma razão de {d(G["pct_taxa_conclusao"])}% (Brasil: {d(BR["taxa_conclusao"])}%). A distinção entre capacidade instalada e matrícula efetiva permanece central: ao longo do livro, "oferta" designa capacidade — um teto, não um fluxo.')

CHAP('6', 'Qualidade e avaliação')
P('Aqui o diagnóstico encontra um ponto sensível. A expansão da oferta só é defensável se acompanhada de verificação de qualidade — e é nesse ponto que esta edição precisa corrigir a anterior.')
P(f'Das {n(VT)} vagas ativas em 2025, {n(G["vagas_avaliadas"])} ({PCT(G["vagas_avaliadas"], VT)}%) pertencem a cursos com resultado no ENADE 2023, e {n(G["vagas_sem_avaliacao"])} ({SEM}%), a cursos sem resultado: {n(G["vagas_sem_avaliacao"] - VS)} presenciais e todas as {n(VS)} semipresenciais. A revisão de julho informava 90,6%, número obtido ao dividir os {G["participantes_enade"]} concluintes que fizeram o exame pelas vagas. Pelo critério correto, o percentual em 2024 era de {d(G24["pct_vagas_sem_avaliacao"])}%.')
STAT4([SEM + '%', 'das vagas sem resultado no ENADE 2023', n(G['vagas_avaliadas']), 'vagas em cursos avaliados'])
FIGURE('fig_avaliacao.png', 'Figura 6.0 — Vagas de 2025 em cursos com e sem resultado no ENADE 2023. Fonte: Censo INEP 2025 / ENADE 2023.', width_mm=110)
P(f'Onde há medida, Goiás fica abaixo da média nacional: o Conceito ENADE médio é {d(UGO["CC"], 2)} em Goiás contra {d(BR["CC"], 2)} no Brasil; o IDD (indicador de valor agregado, sobre {G["cursos_idd"]} cursos) é {d(UGO["IDD"], 2)} contra {d(BR["IDD"], 2)}; e o CPC contínuo é {d(UGO["CPC"], 2)} contra {d(BR["CPC"], 2)}. São os resultados do ciclo 2023, sem edição mais nova. A edição original registrava CC/ENADE/IDD de consulta direta ao INEP, com outra cobertura de cursos (3,64/2,40/2,59), não comparáveis a estes.')
FIGURE('fig_qualidade.png', 'Figura 6.1 — Indicadores de qualidade aferida: Goiás × Brasil. Fonte: INEP/ENADE 2023.', width_mm=140)
P(f'O achado precisa ser lido com cuidado. A ausência de resultado não autoriza a conclusão de que a oferta tem má qualidade: o que os dados mostram é que essa qualidade ainda não foi verificada. Em um sistema majoritariamente privado ({PCT(PRIV, VT)}% das vagas), a avaliação externa é a principal garantia do interesse público, e sua ausência sobre {SEM}% das vagas — inclusive todo o semipresencial — é um risco regulatório relevante, retomado no Capítulo 15 (SWOT) e na Proposição 3 do Capítulo 16.')
H2('Corpo docente, infraestrutura e perfil discente')
P(f'O ciclo avaliativo, onde ocorre, permite examinar a qualidade em outras dimensões. O corpo docente dos cursos avaliados é predominantemente qualificado — {d(G["docente"]["mestres"])}% dos docentes têm mestrado ou doutorado, {d(G["docente"]["regime"])}% atuam em regime integral ou parcial (não horista) e {d(G["docente"]["doutores"])}% são doutores. O dado descreve apenas os cursos avaliados.')
FIGURE('fig_docente_infra.png', 'Figura 6.2 — Corpo docente (% nos cursos avaliados) e dimensões do CPC (escala 1–6). Fonte: ENADE/CPC 2023.', width_mm=160)
pf = G['perfil']
P(f'Nas dimensões avaliadas pelos estudantes no Conceito Preliminar de Curso, a organização didático-pedagógica ({d(G["infra"]["didatico"], 2)}) e a infraestrutura física ({d(G["infra"]["infraestrutura"], 2)}) pontuam bem acima do meio da escala 1–6; a oportunidade de ampliação da formação ({d(G["infra"]["oportunidade"], 2)}) é a dimensão relativamente mais fraca. O perfil dos ingressantes, apurado pelo Censo 2025, é majoritariamente feminino ({d(pf["pct_mulheres"])}%), com presença relevante de pretos, pardos ou indígenas entre quem declarou cor ({d(pf["pct_ppi"])}%), e {d(pf["pct_noturno"])}% das vagas com turno informado são noturnas — compatível com um público que concilia trabalho e estudo. FIES e PROUNI alcançam {d(pf["pct_financiamento"])}% dos ingressantes. Ressalva: o INEP suprime os recortes nos polos; sexo é conhecido para {d(pf["cobertura_sexo"])}% dos ingressantes, e cor e financiamento para apenas {d(pf["cobertura_cor"])}%, que retratam sobretudo o presencial.')
FIGURE('fig_perfil_discente.png', 'Figura 6.3 — Perfil dos ingressantes e turno das vagas. Fonte: Censo INEP 2025.', width_mm=140)

PART('Parte III — As dimensões analíticas', 'A fotografia ganha profundidade quando se acrescentam o tempo, o espaço, a demografia e a comparação interestadual.')

CHAP('7', 'A dimensão temporal: série histórica')
P('O diagnóstico cadastral é uma fotografia; a política pública, porém, precisa do filme. Reconstruindo as datas de criação contidas no e-MEC, a edição original recompôs a trajetória da oferta ao longo de duas décadas: uma onda de expansão concentrada entre 2017 e 2024, majoritariamente por educação a distância, seguida de um refluxo regulatório — a Portaria MEC nº 2.041/2023 suspendeu o credenciamento de EaD em cursos de saúde, e o repique de 2025 correspondeu a uma nova geração de cursos rotulados "semipresenciais".')
FIGURE('fig_serie.png', 'Figura 7.1 — Inscritos ativos no CRF-GO, com projeção 2030. Fonte: CRF-GO.', width_mm=140)
P(f'O Censo 2025 registra o desfecho desse movimento. A EaD, que declarava {n(G24["vagas"]["ead"])} vagas sediadas em Goiás em 2024, não tem curso em atividade em 2025; {n(G["vagas_em_extincao"])} vagas EaD constam em cursos em extinção. O semipresencial estreia como categoria com {n(VS)} vagas sediadas no estado e {G["polos_ativos"]} polos em {G["polos_ativos_municipios"]} municípios (somadas as instituições de fora). A EaD foi encerrada, não cresceu. As vagas dos dois anos não são comparáveis (Quadro 2.2).')
P(f'A extinção é da oferta, não dos estudantes: os cursos EaD ainda somavam {n(MM["ead"])} matrículas em Goiás em 2025 (em 2024, {n(G24["matriculas_por_modalidade"]["ead"])}), e os polos de cursos em extinção estavam em {G["polos_extincao_municipios"]} municípios. Acompanhar a conclusão dessas turmas, e a prática presencial que lhes cabe, é uma tarefa dos próximos anos.')

CHAP('8', 'A dimensão espacial: atlas geoespacial')
P('Distribuindo a oferta pela malha municipal do IBGE e pelas 18 regiões de saúde da SES-GO, obtém-se o mapa da formação ativa e daquilo que está em extinção.')
FIGURE('fig_mapa_oferta.png', 'Mapa 8.1 — Oferta de Farmácia por município, Goiás (246 municípios). Fonte: Censo INEP 2025/IBGE.', width_mm=130)
QUOTE(f'A oferta ativa alcança {G["municipios_ativos"]} municípios ({PCT(G["municipios_ativos"], 246)}% dos 246): {G["municipios_presencial"]} com curso presencial e {SO_POLO} só com polo semipresencial. Os outros {DES} não têm oferta ativa, e a capital concentra mais da metade das vagas presenciais.')
cinco = ', '.join(f'{m} ({n(v)})' for m, v in TOP5_MUN[:-1]) + f' e {TOP5_MUN[-1][0]} ({n(TOP5_MUN[-1][1])})'
P(f'Goiânia responde por {n(G["goiania_vagas"])} das {n(VP)} vagas presenciais do estado ({d(G["goiania_pct"])}%). Os cinco municípios seguintes em volume — {cinco} — somam {n(SOMA5_MUN)} vagas, {PCT(SOMA5_MUN, VP)}% do total presencial.')
regs = sorted(REG.items(), key=lambda kv: -kv[1]['vagas'])[:5] + [('Rio Vermelho', REG['Rio Vermelho']), ('Nordeste II', REG['Nordeste II'])]
TABLE('Quadro 8.1 — Cobertura formadora por região de saúde (SES-GO)',
      [['Região de saúde', 'Macrorregião', 'Municípios c/ oferta ativa', 'Vagas presenciais']] +
      [[nome, r['macrorregiao'], f'{r["municipios_oferta"]} de {r["municipios_total"]}', n(r['vagas']) + ('*' if not r['vagas'] else '')] for nome, r in regs],
      note='*Sem curso presencial: a oferta ativa, quando há, é polo semipresencial, cuja vaga é contada na sede. Fonte: Censo INEP 2025 cruzado com o Plano Diretor de Regionalização da SES-GO (18 regiões). Quadro completo no painel interativo.')
FIGURE('fig_regioes_saude.png', 'Figura 8.1 — Vagas presenciais ativas por região de saúde (SES-GO), 18 regiões. Fonte: Censo INEP 2025 / SES-GO.', width_mm=155)
es = REG['Entorno Sul']
P(f'Um achado central: a região Central, da capital, reúne {PCT(REG["Central"]["vagas"], VP)}% das vagas presenciais, enquanto Nordeste I, Nordeste II, Rio Vermelho e São Patrício II não têm curso presencial, e Nordeste II não tem oferta ativa alguma. A região Entorno Sul, que em 2024 tinha registro em todos os seus {es["municipios_total"]} municípios (em boa parte por polos EaD), tem oferta ativa em {es["municipios_oferta"]}. A oferta segue, portanto, a lógica de mercado — proximidade da capital estadual e de Brasília —, não a distribuição da necessidade assistencial, tema retomado no Capítulo 11.')
P(f'Há {SO_POLO} municípios atendidos apenas por polo semipresencial, sem curso presencial — situação que exige atenção redobrada à verificação da prática presencial obrigatória — e {G["municipios_so_extincao"]} em que resta apenas registro de curso em extinção.')


def _situacao(m):
    return 'Presencial' if m['presencial'] else ('Polo semipresencial' if m['ativo'] else 'Só em extinção')


muns = sorted(DATA['municipios_detalhe'].values(), key=lambda m: (-m['vagas'], not m['presencial'], not m['ativo'], m['nome']))
TABLE(f'Quadro 8.2 — Os {len(muns)} municípios com registro de curso ou matrícula (Censo INEP 2025)',
      [['Município', 'Situação', 'Vagas', 'Cursos', 'IES', 'Matrículas']] +
      [[m['nome'], _situacao(m), n(m['vagas']), n(m['n_cursos']), n(m['n_ies']), n(m['matriculas'])] for m in muns],
      note=f'Vagas: presenciais ativas. Cursos e IES: só a oferta ativa (cursos presenciais e polos). Matrículas: todas, inclusive em cursos em extinção. Os {G["desertos_registro"]} municípios restantes não têm nenhum registro. Fonte: Censo INEP 2025.',
      widths=[0.34, 0.24, 0.10, 0.10, 0.08, 0.14])

CHAP('9', 'Demografia farmacêutica')
P(f'Este capítulo permanece apoiado no CNES e no cadastro do CRF-GO, fontes não afetadas pela mudança de Censo. Em maio de 2026, o CNES registrava {n(CNES)} farmacêuticos em atividade no estado — {d(CNES / POP_IBGE_2022 * 1000, 2)} por mil habitantes (base populacional do Censo IBGE 2022). O CRF-GO, por sua vez, tinha {n(INSCRITOS)} farmacêuticos inscritos em 2024, ante 10.484 em 2020 (~7,5% ao ano).')
STAT4([n(CNES), 'farmacêuticos em atividade (CNES)', n(INSCRITOS), 'inscritos no CRF-GO (2024)'])
P(f'O cruzamento com a base de vagas (Cap. 5) suaviza, mas não elimina, o sinal de saturação: as {n(VT)} vagas anuais equivalem a {RAZAO_CNES} vezes o contingente em atividade registrado no CNES — abaixo das 5,7 vezes da leitura e-MEC original (19.589 vagas), mas ainda um múltiplo expressivo para um fluxo anual sobre um estoque profissional. A distinção entre farmacêutico inscrito (todos os registrados, incluindo inativos) e farmacêutico em atividade (força de trabalho efetiva) permanece essencial: o mercado goiano já é volumoso, e o desafio se desloca da quantidade para a qualificação clínica e a distribuição territorial dos novos formados.')

CHAP('10', 'Benchmark nacional')
P('O Observatório Nacional da Formação Farmacêutica aplica às 27 unidades da federação o mesmo método deste diagnóstico estadual, o que permite posicionar Goiás.')
FIGURE('fig_centro_oeste.png', f'Figura 10.0 — Densidade formativa agregada: Centro-Oeste × Brasil × Sudeste. Fonte: Censo INEP 2025/IBGE {G["pop_ano"]}.', width_mm=105)
TABLE('Quadro 10.1 — Posição de Goiás entre as 27 UFs', [
 ['Indicador', 'Valor (GO)', 'Posição', 'Referência nacional'],
 ['Densidade (vagas/100 mil hab.)', d(G['densidade']), f'{R["vagas_por_100k"]["posicao"]}º', f'{d(BR["densidade"])} (Brasil)'],
 ['ICT — concentração territorial', d(UGO['ICT'], 3), f'{R["ICT"]["posicao"]}º', f'{d(R["ICT"]["mediana"], 3)} (mediana)'],
 ['IAF — adequação formativa', d(UGO['IAF']), f'{R["IAF"]["posicao"]}º', f'{d(R["IAF"]["mediana"])} (mediana)'],
 ['ICON — cobertura assistencial', d(UGO['ICON']), f'{R["ICON"]["posicao"]}º', f'{d(R["ICON"]["mediana"])} (mediana)'],
 ['Conceito ENADE 2023', d(UGO['CC'], 2), f'{R["CC"]["posicao"]}º', f'{d(BR["CC"], 2)} (Brasil, ponderado)'],
], note=f'Fonte: Censo INEP 2025/ENADE-CPC 2023, fórmulas do Observatório Nacional sobre a oferta ativa. No ICT e na densidade, a 1ª posição é o menor ICT e a maior densidade.')
TABLE('Quadro 10.2 — Quanto a definição altera três índices', [
 ['Índice e definição alternativa', 'Valor (GO)', 'Posição', 'Mediana'],
 [f'ICT como publicado nacionalmente ({G["municipios_registro"]} municípios com qualquer registro)', d(UGO['ICT_registro'], 3), f'{R["ICT_registro"]["posicao"]}º', d(R['ICT_registro']['mediana'], 3)],
 ['ICON como publicado nacionalmente (qualquer registro)', d(UGO['ICON_registro']), f'{R["ICON_registro"]["posicao"]}º', d(R['ICON_registro']['mediana'])],
 ['IAF como publicado nacionalmente (qualquer registro)', d(UGO['IAF_registro']), f'{R["IAF_registro"]["posicao"]}º', d(R['IAF_registro']['mediana'])],
 ['IAF com vagas dos cursos avaliados (e não concluintes participantes)', d(UGO['IAF_vagas']), f'{R["IAF_vagas"]["posicao"]}º', d(R['IAF_vagas']['mediana'])],
], note='Calculados pelo mesmo código para as 27 UFs. A última linha conta só a oferta ativa, como o Quadro 10.1.', widths=[0.55, 0.15, 0.13, 0.17])
FIGURE('fig_densidade_uf.png', f'Figura 10.1 — Vagas ativas por 100 mil habitantes, 27 UFs (Goiás em destaque). Fonte: Censo INEP 2025/IBGE {G["pop_ano"]}.', width_mm=155)
P(f'Goiás é o {R["vagas_por_100k"]["posicao"]}º estado em densidade formativa ({d(G["densidade"])} vagas por 100 mil habitantes), acima da densidade nacional ({d(BR["densidade"])}) e da média simples das UFs ({d(BR["densidade_media_uf"])}). A mudança de posição em relação a 2024 (13º) não vem de crescimento: as vagas em Goiás diminuíram, e as do Brasil caíram muito mais, porque a EaD encerrada pesava mais em outros estados — e os dois anos, repita-se, não são comparáveis. Em concentração territorial (ICT), Goiás ocupa posição intermediária ({R["ICT"]["posicao"]}º), um pouco mais concentrado que a mediana; em adequação formativa (IAF), fica abaixo da mediana ({R["IAF"]["posicao"]}º); em cobertura assistencial (ICON), fica um pouco abaixo da mediana ({R["ICON"]["posicao"]}º).')
P(f'Em qualidade aferida, Goiás permanece abaixo da média nacional em todos os indicadores disponíveis: Conceito ENADE {d(UGO["CC"], 2)} contra {d(BR["CC"], 2)} ({R["CC"]["posicao"]}º lugar); IDD {d(UGO["IDD"], 2)} contra {d(BR["IDD"], 2)}; CPC contínuo {d(UGO["CPC"], 2)} contra {d(BR["CPC"], 2)}. A leitura interestadual confirma o achado qualitativo da edição original: Goiás forma com qualidade aferida abaixo da média nacional.')

CHAP('11', 'Formação e necessidade de saúde')
P(f'O ICON de Goiás ({d(UGO["ICON"])}, {R["ICON"]["posicao"]}º lugar) está abaixo da mediana nacional ({d(R["ICON"]["mediana"])}): há {d(UGO["ICON"])} municípios com Farmácia Popular para cada município com oferta ativa. A leitura por região de saúde mostra o que o índice agregado esconde.')
P(f'A Farmácia Popular alcança {G["municipios_fp"]} dos 246 municípios goianos (out/2026) — rede assistencial capilarizada. Entre os {DES} municípios sem oferta ativa, {DES_FP}% já contavam com Farmácia Popular (lista de jun/2026) — potencial concreto de ancoragem para estágios e para uma futura estratégia de interiorização da formação, sem esperar a abertura de novos cursos.')
STAT4([f'{G["municipios_fp"]}/246', 'municípios com Farmácia Popular', DES_FP + '%', 'dos municípios sem oferta ativa têm Farmácia Popular'])
P('O cruzamento por região de saúde (Quadro 8.1) mostra que a formação segue a lógica de mercado — proximidade da capital e da metrópole de Brasília —, e não a distribuição da necessidade assistencial pelas 18 regiões. Regiões mais distantes e mais dependentes do SUS, como Nordeste I e Nordeste II, não têm curso presencial. Detalhar essa necessidade por estabelecimento de saúde (CNES por município) permanece como extração pendente, registrada no Apêndice A7.')

PART('Parte IV — O horizonte', 'Da fotografia territorial à comparação internacional e à extrapolação de cenários — o que esperar adiante.')

CHAP('12', 'O debate internacional')
P('Este capítulo, apoiado em literatura regulatória internacional (ACPE, GPhC, FIP/OMS) e não em dados estaduais, permanece integralmente válido nesta edição. Nenhum grande regulador de referência internacional admite formação em Farmácia integralmente a distância: todos exigem prática presencial supervisionada, verificável e vinculada a campos de estágio credenciados. O Índice de Alinhamento com o Padrão Internacional (IAPI) de Goiás é 0,60 — alinhamento moderado, puxado pela vedação normativa recente (Decreto nº 12.456/2025), mas ainda limitado pela fragilidade da verificação da prática.')

CHAP('13', 'Cenários 2024–2050')
P('As projeções de inscritos no CRF-GO permanecem inalteradas nesta edição, por serem construídas sobre a série histórica de registro profissional (CRF-GO), não sobre o Censo. Partindo de 14.000 inscritos em 2024, três cenários de crescimento anual (3%, 5% e 7%) projetam, respectivamente, 16.700, 20.100 e 21.000 inscritos em 2030 — chegando, em 2050, a um intervalo entre 30.100 (cenário contido) e 81.300 (cenário expansionista).')
FIGURE('fig_cenarios.png', 'Figura 13.1 — Cenários de crescimento de inscritos no CRF-GO, 2024–2050. Fonte: CRF-GO (projeção).', width_mm=150)
P('São projeções (cenário), não dados observados: extrapolações de premissas explícitas sobre a base de 2024, não previsões. O leitor deve tomá-las como referência de ordem de grandeza para o planejamento, não como meta.')

CHAP('14', 'Marco legal')
P(f'Sob o Decreto nº 12.456/2025, a Farmácia não pode mais ser ofertada integralmente a distância; o único formato não presencial admitido é o semipresencial, com piso de presencialidade obrigatório. É exatamente sobre a oferta que ainda não foi submetida a ciclo avaliativo — {SEM}% das vagas, entre elas todas as semipresenciais — que devem recair as exigências de qualidade prévia, convertendo a expansão recente de aposta regulatória em qualidade verificada. O antecedente histórico permanece o mesmo da edição original: a proposta original das Diretrizes Curriculares de 2017 chegou a esboçar restrições à EaD em Farmácia, retiradas do texto final; o país levou quase uma década para retomar essa restrição, agora pelo Decreto de 2025.')

PART('Parte V — Síntese e proposições', 'Do diagnóstico atualizado às recomendações — o que fazer com o que os dados, comparáveis nacionalmente, mostram.')

CHAP('15', 'Síntese: SWOT e achados')
H2('Forças')
LI(f'Mercado pulverizado e competitivo (HHI {d(G["HHI"], 3)}; {G["ies_com_vaga"]} IES com vagas sob {G["mantenedoras"]} mantenedoras) — baixo risco de dependência de poucos grandes grupos.')
LI(f'Predominância presencial ({PCT(VP, VT)}% das vagas ativas) — favorece a verificação de prática exigida pelo novo marco regulatório.')
LI(f'Rede assistencial capilarizada: Farmácia Popular presente em {G["municipios_fp"]} dos 246 municípios.')
H2('Fraquezas')
LI(f'Avaliação incompleta: {SEM}% das vagas em cursos sem resultado no ENADE 2023, incluindo todo o semipresencial.')
LI('Qualidade aferida abaixo da média nacional em todos os indicadores disponíveis (ENADE, IDD, CPC).')
LI(f'Adequação formativa (IAF) abaixo da mediana nacional ({R["IAF"]["posicao"]}º lugar de 27).')
H2('Oportunidades')
LI(f'{DES} municípios sem oferta ativa, {DES_FP}% deles já com Farmácia Popular — campo de prática e interiorização sem esperar novos cursos.')
LI('Decreto nº 12.456/2025 cria janela regulatória para exigir qualidade prévia da oferta semipresencial.')
H2('Ameaças')
LI(f'Expansão do semipresencial antes de qualquer avaliação: em 2025 já são {n(VS)} vagas em um único curso sediado no estado.')
LI(f'Concentração em Goiânia ({d(G["goiania_pct"])}% das vagas presenciais) mantém pressão sobre a infraestrutura de estágio na capital.')
STAT4([SEM + '%', 'Vagas sem resultado no ENADE 2023', d(G['goiania_pct']) + '%', 'Concentração em Goiânia'])

CHAP('16', 'Proposições para a nova DCN')
P('Seis proposições, detalhadas em linguagem de minuta no Anexo I, derivam diretamente do diagnóstico:')
LI('Carga horária prática em todas as modalidades — vedada substituição integral por atividades a distância.')
LI('Núcleo de competências clínicas obrigatório, orientado ao SUS (74% da população goiana é SUS-dependente).')
LI('Garantia de qualidade prévia na oferta semipresencial — condicionar autorização à infraestrutura de prática e a processos de avaliação verificáveis, já que a oferta semipresencial ainda não tem nenhum resultado de ENADE.')
LI('Competências em tecnologia, dados e inovação no currículo.')
LI(f'Extensão e integração territorial com o SUS, priorizando os {DES} municípios sem oferta ativa — {DES_FP}% dos quais já contam com Farmácia Popular como ponto de ancoragem.')
LI('Avaliação por competências (OSCE/OSPE, portfólios), complementando os instrumentos cognitivos tradicionais.')

CHAP('17', 'Plano estratégico do CRF-GO')
LI('Monitorar. Painel público de vagas, modalidade, situação do curso e avaliação por território (município e região de saúde), com cadência semestral, usando esta mesma base Censo INEP/ENADE como referência.')
LI('Incidir. Levar as evidências à revisão da DCN e às audiências do CNE/MEC, com o quadro comparativo interestadual (Cap. 10) como argumento de posicionamento nacional.')
LI('Verificar. Articular com a SES-GO a integração dos microdados municipais de saúde (CNES por estabelecimento) às 18 regiões de saúde já incorporadas a este estudo (Cap. 8 e 11).')

CHAP('18', 'Conclusão')
P(f'A formação farmacêutica em Goiás, lida sobre o Censo da Educação Superior 2025, mantém o essencial do diagnóstico — concentração na capital, qualidade aferida abaixo da média nacional e uma parte da oferta sem verificação externa. Mudam duas coisas. A primeira é do país: a EaD deixou de ser capacidade, e o semipresencial passou a ser medido, ainda sem avaliação. A segunda é deste estudo: a parcela de vagas sem resultado no ENADE é de {SEM}%, e não os 90,6% antes informados. A correção reduz a dimensão do problema, mas não o resolve, e indica onde ele está: nos cursos ainda não avaliados e no formato que substituiu a EaD. O convite permanece o mesmo: tratar a formação farmacêutica como infraestrutura do sistema de saúde, medi-la com o rigor que essa função exige, e atualizar a leitura a cada novo ciclo de dados — no painel interativo do CRF-GO e no Observatório Nacional da Formação Farmacêutica.')
