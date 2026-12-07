# -*- coding: utf-8 -*-
"""Parte VI (apendices) + pos-textuais. Importado depois de book_content pelo montador."""
from book_numeros import *  # noqa: F401,F403
from book_numeros import P as PCT
from book_content import PART, CHAP, H2, P, LI, TABLE, QUOTE  # P aqui e o paragrafo

PART('Parte VI — Aparato analítico e benchmark internacional', 'Os índices próprios do Observatório, o benchmark interestadual, o modelo causal e a comparação com quatro referências regulatórias internacionais.')

CHAP('A1', 'Sistema Integrado de Índices (SII)')
P('Este apêndice reúne os treze índices do Observatório da Formação Farmacêutica em Goiás, calculados sobre o Censo INEP 2025 e publicados também no painel interativo do CRF-GO, para que o número citado neste livro seja o mesmo do instrumento. Três deles não têm valor nesta edição.')
v = lambda i: IDX[i]['valor_txt']
TABLE('Tabela A1.1 — Os treze índices do Observatório, Goiás (Censo 2025)', [
 ['Índice', 'Valor', 'Leitura'],
 ['ICT — Concentração Territorial', v('ict'), f'{R["ICT"]["posicao"]}º de 27 UFs; mediana nacional {d(R["ICT"]["mediana"], 3)}'],
 ['IIR — Interiorização Real', v('iir'), f'{G["municipios_ativos"]} de 246 municípios com oferta ativa'],
 ['IVA — Vácuo Avaliativo', v('iva'), f'{SEM}% das vagas sem resultado no ENADE 2023'],
 ['IDP — Dependência Privada', v('idp'), f'{PCT(G["publico_vagas"], VT)}% das vagas em rede pública'],
 ['IAS — Alinhamento com o SUS (IAPI)', v('ias'), 'construção qualitativa sobre a norma; inalterada'],
 ['IRR — Risco Regulatório', v('irr'), 'dependia do IVA anterior; aguarda recalibração'],
 ['IPR — Prioridade Regional', v('ipr'), 'requer CNES por município + malha SES-GO'],
 ['ISO — Sustentabilidade da Oferta', v('iso'), 'valor anterior não reproduzível'],
 ['IAF — Adequação Formativa', v('iaf'), f'{R["IAF"]["posicao"]}º de 27 UFs; mediana nacional {d(R["IAF"]["mediana"])} (ver Quadro 10.2)'],
 ['ICON — Cobertura Assistencial', v('icon'), f'{R["ICON"]["posicao"]}º de 27 UFs; mediana nacional {d(R["ICON"]["mediana"])}'],
 ['HHI — Concentração de Mercado', v('hhi'), f'pulverizado ({G["ies_com_vaga"]} IES com vagas / {G["mantenedoras"]} mantenedoras)'],
 ['E — Equidade Territorial', v('e'), '= 1 − ICT'],
 ['ICON-deserto', v('icon_deserto'), f'{DES_FP}% dos municípios sem oferta ativa têm Farmácia Popular'],
], note=f'Fonte: Censo INEP 2025/ENADE-CPC 2023 ({EXTRACAO}); Farmácia Popular. Fórmulas e limitações de cada índice no painel interativo (seção "Índices próprios").', widths=[0.37, 0.18, 0.45])
P(f'Leitura do conjunto. O IVA ({v("iva")}) indica que uma em cada quatro vagas está em curso ainda sem resultado de avaliação. A IIR ({v("iir")}) mostra que a oferta ativa chega a poucos municípios, e o ICT ({v("ict")}), uma concentração um pouco acima da mediana nacional. O IRR e o ISO ficam sem valor: o primeiro porque dependia da medida de avaliação corrigida e de componentes qualitativos sem cálculo documentado; o segundo porque o número anterior não se reproduz a partir das grandezas que o definiam.')

CHAP('A2', 'Benchmark interestadual e posição relativa')
P('Medir Goiás contra si mesmo não basta para uma obra de referência nacional. Sobre a base do Censo INEP 2025, comparável entre as 27 unidades da federação, a densidade formativa das UFs permite situar o estado em distribuição, e não apenas em ranking ordinal.')
TABLE('Quadro A2.1 — Densidade formativa (vagas ativas/100 mil hab.), cinco maiores e Goiás',
      [['UF', 'Vagas/100 mil hab.', 'Posição']] +
      [[UF_NOME[u], d(val), f'{i}º'] for i, (u, val) in enumerate(G['maiores_5_densidade'], 1)] +
      [['Goiás', d(G['densidade']), f'{R["vagas_por_100k"]["posicao"]}º']],
      note=f'Fonte: Censo INEP 2025/IBGE {G["pop_ano"]}, 27 UFs.')
P(f'A densidade média simples das 27 unidades é de {d(BR["densidade_media_uf"])} vagas por 100 mil habitantes, com desvio-padrão de {d(BR["densidade_desvio_uf"])}. Goiás, com {d(G["densidade"])}, situa-se a {d(abs(G["densidade_z"]), 2)} desvio-padrão acima da média — {R["vagas_por_100k"]["posicao"]}º lugar. A edição original posicionava o estado 1,16 desvio-padrão acima da média (3º lugar) usando uma métrica distinta (cursos por milhão de habitantes) e uma base de vagas {d(19589 / VT)} vezes maior. As duas métricas respondem a perguntas diferentes; adota-se a de vagas por habitante por ser a que o Observatório Nacional aplica de forma uniforme às 27 UFs.')
QUOTE(f'Achado atualizado. Goiás está acima da média das UFs em densidade formativa (z = +{d(G["densidade_z"], 2)}, {R["vagas_por_100k"]["posicao"]}º lugar), posição que decorre do encerramento da EaD no país, não de expansão no estado. A razão entre vagas anuais e farmacêuticos em atividade no CNES ({RAZAO_CNES}×, Cap. 9) segue sendo o sinal de saturação a acompanhar.')
P('Em concentração territorial (ICT) e adequação formativa (IAF), Goiás permanece em posição intermediária a discretamente abaixo da mediana nacional (Cap. 10, Quadro 10.1) — quadro mais nuançado do que um único indicador de densidade seria capaz de expressar.')

CHAP('A3', 'Modelo causal: por que aconteceu')
P('Um diagnóstico de referência precisa explicar mecanismos, não apenas registrar resultados. A recomposição modal identificada no cadastro e-MEC (Cap. 7) — da educação a distância para o rótulo "semipresencial" — não foi um fenômeno de mercado espontâneo: foi a resposta de um setor majoritariamente privado a uma sucessão de mudanças regulatórias. A cadeia causal permanece válida como explicação do movimento cadastral; o Censo 2025 mostra o seu reflexo, até aqui parcial, nas vagas.')
TABLE('Tabela A3.1 — Cadeia causal da recomposição modal (2017–2026)', [
 ['Elo', 'Fator', 'Mecanismo'],
 ['Causa estrutural 1', 'Economia de escala da EaD', 'Custo marginal baixo por vaga incentiva oferta de grande porte'],
 ['Causa estrutural 2', f'Oferta pública mínima ({PCT(G["publico_vagas"], VT)}% das vagas)', 'Ausência de contrapeso público desloca o controle para a avaliação externa'],
 ['Causa estrutural 3', 'Defasagem da verificação', 'Cursos novos não completam ciclo avaliativo antes de operar em escala'],
 ['Gatilho', 'Portaria MEC nº 2.041/2023', 'Suspende credenciamento de EaD em saúde; inflexão da série cadastral em 2023'],
 ['Transmissão', 'Reetiquetagem modal', 'Registro cadastral migra de EaD para "semipresencial"'],
 ['Desfecho no Censo 2025', f'EaD em extinção; {n(VS)} vagas semipresenciais', f'O formato novo opera sem avaliação; {SEM}% das vagas sem resultado no ENADE 2023'],
], note='Cadeia causal preservada da edição original (explica o movimento cadastral e-MEC); desfecho atualizado com o Censo 2025.')
P('Implicação causal. Como o gatilho foi normativo, a correção também o é. Instrumentos regulatórios que condicionem a operação à verificação prévia de qualidade atingem a raiz do problema; intervenções de mercado (concorrência, preço), não. É a base lógica das proposições priorizadas em A5.')

CHAP('A4', 'Consequências e análise preditiva')
P(f'O futuro da força de trabalho não está determinado; é resultado de escolhas presentes. O Censo 2025 registra em Goiás {n(G["matriculas"])} matrículas, {n(G["ingressos"])} ingressantes e {n(G["concluintes"])} concluintes (razão pontual de conclusão de {d(G["pct_taxa_conclusao"])}% das matrículas). Matrículas somam várias turmas e incluem cursos em extinção; por isso não se calcula aqui taxa de ocupação sobre a vaga anual.')
P(f'O risco identificado na edição original — descolamento entre quem se forma e quem efetivamente atua — permanece presente: as {n(VT)} vagas anuais equivalem a {RAZAO_CNES} vezes o contingente em atividade (Cap. 9), ante 5,7 vezes na leitura original. A queda decorre da mudança de base e do encerramento da EaD, não de maior absorção assistencial. A alavanca de política permanece dupla: ampliar papéis clínicos e digitais que absorvam o contingente formado, e conter a expansão de vagas sem verificação de qualidade.')

CHAP('A5', 'Priorização de intervenções')
P('Diagnóstico e causa convergem para a ação. As proposições do estudo, somadas ao instrumento de monitoramento (A6), são ordenadas por impacto esperado e viabilidade de implementação, segundo avaliação qualitativa do grupo técnico. O produto é uma matriz de decisão, não um ranking definitivo.')
P('Três intervenções ocupam o quadrante de prioridade alta — impacto e viabilidade elevados: a garantia de qualidade prévia no semipresencial (P3), hoje inteiramente sem resultado de avaliação; o piso de prática verificável em toda modalidade (P1), que protege o núcleo profissional; e o painel de monitoramento por índices (M1), que torna o diagnóstico permanente — e que as sucessivas edições deste livro demonstram ser necessário: as diferenças entre elas são, em si, o argumento a favor de um painel vivo e auditável. A avaliação por competências (P6) e a extensão territorial (P5) têm alto impacto, porém viabilidade menor, e demandam construção institucional de médio prazo.')

CHAP('A6', 'Painel de monitoramento contínuo')
P('Uma obra de referência não se encerra no diagnóstico: institui o instrumento que o mantém vivo. O painel a seguir opera sobre os índices do Observatório (A1), com linha de base nesta edição, meta, fonte e cadência, de modo que o CRF-GO, e qualquer Conselho Regional, possa acompanhar a trajetória ano a ano.')
TABLE(f'Tabela A6.1 — Painel de indicadores (linha de base {DATA_EDICAO})', [
 ['Indicador', 'Base (GO)', 'Meta', 'Fonte', 'Cadência'],
 ['IVA — vácuo avaliativo', v('iva'), '↓ (meta a redefinir)', 'Censo INEP/ENADE', 'anual/trienal'],
 ['IDD médio', d(UGO['IDD'], 2), f'≥ {d(BR["IDD"], 2)} (Brasil)', 'ENADE (ciclo)', 'trienal'],
 ['ICT — concentração territorial', v('ict'), '↓ tendência', 'Censo INEP', 'anual'],
 ['IIR — interiorização real', v('iir'), '↑ tendência', 'Censo INEP', 'anual'],
 ['Densidade em atividade (CNES)', d(CNES / POP_IBGE_2022 * 1000, 2) + '/mil', 'série histórica', 'CNES/TABNET', 'anual'],
 ['IAF — adequação formativa', v('iaf'), f'≥ {d(R["IAF"]["mediana"])} (mediana)', 'Observatório Nacional', 'anual'],
], note='Fonte: painel interativo do Observatório da Formação Farmacêutica em Goiás (CRF-GO/GT de Ensino). A meta anterior do IVA (até 0,50) referia-se à medida incorreta.')
P('Do dado à decisão, e da decisão à medida: o índice que não se atualiza envelhece; o que se atualiza cobra resultado. Esta edição, que atualiza o Censo e corrige definições, é a demonstração prática desse princípio.')

CHAP('A7', 'Registro de lacunas e agenda de dados')
P('A credibilidade de uma referência mede-se também pelo que ela declara não saber. Quatro extrações dirigidas completariam o aparato e fechariam os índices hoje parciais ou pendentes.')
TABLE('Tabela A7.1 — Registro de lacunas', [
 ['Lacuna', 'Extração necessária', 'Índice/capítulo afetado'],
 ['A — Orientação clínica dos PPC', 'Análise de conteúdo dos projetos pedagógicos', 'Componente do IAS (IAPI)'],
 ['B — Necessidade assistencial por território', 'CNES por estabelecimento, cruzado com as 18 regiões de saúde', 'IPR — ainda "Dado a integrar"'],
 ['C — Fluxo de egressos', 'RAIS/Novo CAGED (CBO 2234-05)', 'Definição do ISO e empregabilidade'],
 ['D — Ano de autorização por curso', 'Extração e-MEC dirigida ou nova consulta bulk', 'Filtro "Ano de autorização" do painel — ainda "Dado a integrar"'],
], note='A malha de 18 regiões de saúde da SES-GO está incorporada (Cap. 8 e 11); o CNES por estabelecimento e a autorização por curso no e-MEC permanecem pendentes.')
P('Próximos módulos da obra. Este volume mantém o plano original: (II) aparato analítico — entregue; (III) benchmark internacional de modelos regulatórios — entregue (A8-A9); (IV) mapa municipal de convergência oferta–necessidade — parcialmente entregue via regiões de saúde (Cap. 8), pendente o detalhamento por estabelecimento CNES; (V) manual de replicação do Observatório para os 27 Conselhos Regionais.')

CHAP('A8', 'Benchmark internacional de modelos regulatórios')
P('A pergunta que organiza este capítulo não é pedagógica, e sim regulatória: como os sistemas maduros disciplinam a educação a distância e híbrida em Farmácia? Este capítulo não depende da base e-MEC/Censo e permanece integralmente válido da edição original.')
P('Nos Estados Unidos, a agência acreditadora (ACPE) reconhece programas de Doctor of Pharmacy ofertados por educação a distância, com reconhecimento federal renovado até 2031 — mas condicionado: o componente experiencial deve ocorrer presencialmente em locais de prática supervisionados, chegando a um terço do currículo. No Reino Unido, o GPhC admite modalidades a distância em determinadas trilhas, sempre com piso de dias presenciais e horas de prática supervisionada. No plano global, a FIP consolidou, desde 2016, uma educação baseada em necessidades e competências, articulada à Estratégia Global da OMS para a força de trabalho até 2030 — que projeta déficit de 18 milhões de trabalhadores de saúde, concentrado em países de renda baixa e média.')
TABLE('Tabela A8.1 — Modelos regulatórios: comparação internacional', [
 ['Dimensão', 'EUA (ACPE)', 'Reino Unido (GPhC)', 'Norma global (FIP/OMS)', 'Brasil (Decreto 12.456/2025)'],
 ['EaD plena permitida?', 'Não', 'Não', 'Não recomendada', 'Não (vedada)'],
 ['Prática presencial obrigatória?', 'Sim (IPPE/APPE)', 'Sim (horas mínimas)', 'Sim (baseada em necessidades)', 'Sim em norma; verificação frágil'],
 ['Avaliação externa prévia?', 'Sim (acreditação)', 'Sim (acreditação prévia)', 'Recomendada', f'Defasada (em GO, {SEM}% sem ENADE)'],
], note=f'Fonte: ACPE Standards 2025; GPhC; FIP Development Goals 2020; OMS Global Strategy on HRH 2030; Decreto nº 12.456/2025. Coluna Brasil atualizada com o Censo 2025 (IVA = {v("iva")}).', widths=[0.24, 0.17, 0.19, 0.20, 0.20])
P('Achado-síntese. Nenhuma das referências admite curso de Farmácia integralmente a distância. A convergência internacional não recai sobre a modalidade de entrega do ensino teórico — que pode ser remota —, e sim sobre dois invariantes: a prática experiencial presencial e supervisionada, e a avaliação externa prévia à operação em escala.')

CHAP('A9', 'Alinhamento do marco brasileiro e implicação para a DCN')
P('Posto o marco brasileiro contra o padrão internacional, o diagnóstico ganha precisão estratégica. A vedação da EaD plena em saúde, instituída em 2025, coloca o Brasil em linha com a norma global. O ponto de divergência não é a modalidade — é a verificação.')
P(f'O Índice de Alinhamento Regulatório (IAS/IAPI) situa o marco brasileiro em 0,60 numa escala de 0 a 1 — inalterado desde a edição original, por ser uma construção qualitativa sobre a norma, não sobre o estoque de vagas. A nota é puxada para cima pela vedação da EaD plena e pela exigência formal de núcleo clínico, e para baixo por duas lacunas: a avaliação externa prévia, comprometida quando {SEM}% das vagas, entre elas todas as semipresenciais, não têm resultado de avaliação (IVA, Apêndice A1), e a verificação da prática presencial no formato semipresencial, hoje frágil.')
P('Implicação para a nova DCN. A revisão das Diretrizes Curriculares Nacionais não precisa reabrir o debate de modalidade — esse já está resolvido em linha com o mundo. Precisa fechar o flanco da verificação. Três dispositivos elevam o IAS e reduzem o IVA: exigir prática presencial supervisionada com carga e registro auditáveis em todas as modalidades; condicionar a operação em escala à avaliação externa prévia, e não posterior; e tornar o núcleo clínico-experiencial um requisito aferível por competências, não apenas declarado.')
QUOTE('O mundo não discute mais se a Farmácia pode ser totalmente a distância. Discute como garantir prática verificável e qualidade aferida — e é nesse ponto que o Brasil, e Goiás em particular, têm o que avançar.')

CHAP(None, 'Referências')
LI('BRASIL. Ministério da Educação. Sistema e-MEC — Consulta Pública Avançada. Brasília: MEC, extração de 25/06/2026 (Goiás e nacional).')
LI('INEP. Censo da Educação Superior 2025: microdados. Brasília: INEP/MEC, 2026. Publicados em 26/11/2026; processados em 07/12/2026.')
LI('INEP. Censo da Educação Superior 2024: microdados (usados na comparação e na reprodução da revisão anterior). Brasília: INEP/MEC, 2025.')
LI('INEP. Microdados do ENADE e indicadores CPC 2023. Brasília: INEP/MEC, 2025.')
LI(f'IBGE. Estimativas da população ({G["pop_ano"]}) e Censo Demográfico 2022 — Goiás e Brasil.')
LI('SECRETARIA DE ESTADO DA SAÚDE DE GOIÁS (SES-GO). Plano Diretor de Regionalização — 18 regiões de saúde, 5 macrorregiões. Disponível em goias.gov.br/saude/regionais-de-saude. Consultado em 09/07/2026.')
LI('CONSELHO FEDERAL DE FARMÁCIA (CFF). Dados demográficos e profissionais da categoria. Brasília: CFF, 2010–2024.')
LI('CRF-GO. Registros de inscritos. Goiânia, 2020; 2024.')
LI('BRASIL. Ministério da Saúde. Programa Farmácia Popular do Brasil — cobertura municipal, competências jun/2026 e out/2026; CNES/DATASUS, mai/2026.')
LI('IPEA; CFF. Mercado de trabalho do farmacêutico no Brasil, 2021–2023.')
LI('FIP. Global Competency Framework (GbCFv2). Haia: International Pharmaceutical Federation, 2020.')
LI('AACP/ACPE. CAPE Educational Outcomes; ACPE Standards 2025; COEPA, 2022.')
LI('BRASIL. Portaria MEC nº 2.041/2023; Portaria MEC nº 158/2024; Decreto nº 12.456/2025; Leis nº 3.820/1960, 5.991/1973 e 13.021/2014; Res. CNE/CES nº 2/2002, 6/2017 e 7/2018.')
LI('OBSERVATÓRIO NACIONAL DA FORMAÇÃO FARMACÊUTICA. Dados por unidade federativa, Censo 2025. Goiânia, 2026.')

CHAP(None, 'Apêndice metodológico')
P(f'Em cumprimento ao princípio de não fabricação, este apêndice registra, com transparência, o que permanece sem evidência direta e o método para obtê-lo nesta edição ({DATA_EDICAO}).')
TABLE(f'Tabela A.1 — Registro de dados: incorporados e pendentes ({DATA_EDICAO})', [
 ['Dado', 'Situação'],
 ['Vagas, IES, modalidade, concentração', 'Incorporado — Censo INEP 2025 (Cap. 4, 5, 8)'],
 ['Situação do curso (ativo, extinto, em extinção)', 'Incorporado — Censo INEP 2025 (Cap. 4 e 7)'],
 ['Qualidade (ENADE, IDD, CPC)', 'ENADE/CPC 2023, sem ciclo mais novo (Cap. 6, 10)'],
 ['Município de oferta', 'Incorporado — microdado municipal do Censo (Cap. 8)'],
 ['Matrículas, ingressantes, concluintes', 'Incorporado — Censo INEP 2025 (Cap. 5)'],
 ['Perfil dos ingressantes', 'Incorporado com supressão nos polos — Censo INEP 2025 (Cap. 6)'],
 ['Região/macrorregião de saúde (SES-GO)', 'Incorporado — 246 municípios, 18 regiões (Cap. 8, 11)'],
 ['Benchmark Goiás × Brasil × 27 UFs', 'Incorporado — método do Observatório Nacional (Cap. 10, Apêndice A2)'],
 ['Densidade de farmacêuticos em atividade (GO)', 'CNES/TABNET, mai/2026 = 3.408 (0,48/mil). Detalhamento por estabelecimento pendente.'],
 ['Situação cadastral e-MEC', 'e-MEC jun/2026, não atualizada (Cap. 4)'],
 ['Necessidade assistencial por região de saúde', 'Parcial (oferta por região, Cap. 8); necessidade (CNES por estabelecimento) pendente'],
 ['Ano de autorização por curso', 'Pendente — e-MEC não publica base aberta em lote (Apêndice A7)'],
 ['Empregabilidade e renda dos egressos', 'Pendente — RAIS e Novo CAGED (CBO 2234-05)'],
], note=None, widths=[0.42, 0.58])
P('Nota de encerramento. Esta edição atualiza para o Censo da Educação Superior 2025 a base de vagas, modalidade, concentração e matrículas, mantém o ENADE/CPC 2023 e corrige definições usadas na revisão de julho, descritas na Nota desta edição. Os capítulos não afetados pela base (território, demografia via CNES/CRF-GO, cenários, debate internacional e marco legal) permanecem os mesmos. O painel interativo do CRF-GO e o Observatório Nacional da Formação Farmacêutica são as referências vivas desta obra.')
P(f'GT de Ensino — Conselho Regional de Farmácia do Estado de Goiás (CRF-GO). Autor: Farmacêutico Dr. Edson Sidião de Souza Júnior. Edição original: 25/06/2026. Revisão com o Censo 2024: 09/07/2026. Atualização com o Censo 2025: {DATA_EDICAO}.')

CHAP(None, 'Anexo I — Minuta de proposições para a DCN')
P('As seis proposições do Capítulo 16 são reapresentadas a seguir em linguagem de minuta, redigidas como dispositivos passíveis de incorporação à futura Resolução do Conselho Nacional de Educação que instituir as novas Diretrizes Curriculares Nacionais do curso de Farmácia. A numeração dos artigos é meramente indicativa. Cada dispositivo é acompanhado de breve justificativa, com remissão ao capítulo de evidência correspondente — atualizada nesta edição onde a evidência mudou.')
H2('Proposição 1 — Carga horária prática em todas as modalidades')
P('Art. 1º O projeto pedagógico do curso de Farmácia assegurará, em qualquer modalidade de oferta, percentual mínimo de carga horária destinada a atividades práticas presenciais e de ensino em serviço, vedada a sua substituição integral por atividades a distância.')
P('§ 1º Consideram-se atividades práticas, para os fins deste artigo, os estágios supervisionados, as práticas laboratoriais, a farmácia-escola e as atividades desenvolvidas em estabelecimentos de saúde sob supervisão de farmacêutico.')
P('§ 2º A instituição comprovará, antes do início de funcionamento de cada turma, a infraestrutura e os campos de prática necessários ao cumprimento do percentual mínimo.')
P(f'Justificativa. O estudo mostra que {SEM}% das vagas do estado estão em cursos sem resultado de avaliação (Cap. 6), inclusive toda a oferta semipresencial (Cap. 7). Um piso de prática verificável protege o núcleo profissional da formação independentemente da modalidade.')
H2('Proposição 2 — Núcleo de competências clínicas')
P('Art. 2º A formação contemplará núcleo obrigatório de competências voltadas ao cuidado em saúde, compreendendo, no mínimo, o raciocínio clínico, o acompanhamento farmacoterapêutico, a assistência farmacêutica e a atuação no Sistema Único de Saúde.')
P('Parágrafo único. As competências de que trata o caput serão descritas em termos de resultados de aprendizagem observáveis e progressivamente confiáveis ao longo do curso.')
P(f'Justificativa. Goiás é fortemente dependente do SUS (74% da população) e possui rede de assistência farmacêutica capilarizada — a Farmácia Popular alcança {G["municipios_fp"]} dos 246 municípios (Cap. 3 e 11); a formação deve orientar-se ao cuidado clínico e à inserção no sistema público.')
H2('Proposição 3 — Garantia de qualidade na educação a distância')
P('Art. 3º Vedada a oferta de Farmácia integralmente a distância, o credenciamento e a autorização de cursos no formato semipresencial condicionam-se à comprovação prévia de infraestrutura de prática, corpo docente qualificado e processos de avaliação verificáveis.')
P('Parágrafo único. A oferta de que trata o caput submeter-se-á a avaliação externa em prazo não superior ao do primeiro ciclo avaliativo subsequente ao início de funcionamento.')
P(f'Justificativa. Sob o Decreto nº 12.456/2025, a Farmácia não pode mais ser ofertada integralmente a distância; o único formato não presencial admitido é o semipresencial. No Censo 2025, nenhuma das {n(VS)} vagas semipresenciais sediadas em Goiás tem resultado de ENADE (Cap. 6): é sobre elas que devem recair, antes da expansão, as exigências de qualidade.')
H2('Proposição 4 — Tecnologia, dados e inovação')
P('Art. 4º O currículo incorporará competências relativas às tecnologias de informação e comunicação aplicadas à saúde, à telefarmácia, à análise de dados, à inteligência artificial e à farmacogenômica, na perspectiva do uso seguro e ético dessas ferramentas no cuidado farmacêutico.')
P('Justificativa. A revisão internacional aponta a literacia digital e de dados como fronteira da formação farmacêutica (Cap. 12), competência ainda incipiente na oferta goiana.')
H2('Proposição 5 — Extensão e integração territorial com o SUS')
P('Art. 5º A extensão curricularizada será desenvolvida preferencialmente em articulação com a rede de atenção à saúde, contemplando territórios de menor oferta formadora e assistencial.')
P('Parágrafo único. As instituições buscarão formalizar, com os gestores do SUS, campos de estágio, projetos de extensão e iniciativas de telefarmácia supervisionada que ampliem a presença da formação para além dos grandes centros.')
P(f'Justificativa. O curso presencial está em {G["municipios_presencial"]} dos 246 municípios, com {d(G["goiania_pct"])}% das vagas presenciais na capital, enquanto a Farmácia Popular alcança {G["municipios_fp"]} municípios — inclusive {DES_FP}% dos {DES} sem oferta ativa (Cap. 8 e 11), candidatos naturais a campos de prática.')
H2('Proposição 6 — Avaliação por competências')
P('Art. 6º A avaliação do estudante adotará, progressivamente, instrumentos de aferição de desempenho por competências, tais como exames clínicos objetivos estruturados (OSCE/OSPE) e portfólios reflexivos, complementando os instrumentos tradicionais de avaliação cognitiva.')
P('Justificativa. A qualidade aferida dos cursos goianos situa-se abaixo da média nacional em todos os indicadores disponíveis — ENADE, IDD e CPC (Cap. 10); a avaliação por desempenho, consolidada internacionalmente (Cap. 12), eleva a confiabilidade da formação clínica.')
P('Nota de encaminhamento. Sugere-se que esta minuta seja submetida, pela presidência do CRF-GO, ao Conselho Federal de Farmácia e à Secretaria de Educação Superior do MEC, como contribuição formal do estado de Goiás ao processo de revisão das Diretrizes Curriculares Nacionais.')
P(f'Minuta elaborada pelo GT de Ensino do CRF-GO (2026), de autoria do Farmacêutico Dr. Edson Sidião de Souza Júnior, com base nas evidências do presente estudo (base Censo INEP 2025, {DATA_EDICAO}). Texto sujeito a revisão jurídica antes de protocolo.')
