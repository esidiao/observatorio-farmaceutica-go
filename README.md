# Observatório da Formação Farmacêutica em Goiás

Plataforma interativa de dados sobre a formação farmacêutica no estado de Goiás — vagas, cursos, IES, qualidade aferida (ENADE/CPC), concentração territorial, regiões de saúde e índices próprios, ao lado do livro técnico-científico completo.

**CRF-GO · GT de Ensino** · Autor: Farm. Dr. Edson Sidião de Souza Júnior

## Edições

| Edição | Base | Onde |
|---|---|---|
| **Censo 2025** (atual) | Censo da Educação Superior 2025, publicado pelo INEP em 26/11/2026 e processado em 07/12/2026 | `index.html`, `CRF-GO_Livro_Formacao_Farmaceutica_GO.pdf`, `book-src/` |
| Censo 2024 (julho/2026), apresentada ao XII ENCCF — Brasília/DF, 23–24 jul 2026 | Censo 2024, extração de 27/06/2026 | `edicoes/censo-2024/` (preservada sem alteração) |

**Vagas de 2024 e de 2025 não são comparáveis**: o Censo 2024 não informava a situação do curso nem registrava o semipresencial. A edição 2025 conta como capacidade só a oferta em atividade (polo = local de oferta com registro de aluno no Censo) e corrige definições da edição anterior — ver [`book-src/REPRODUCAO_2024.md`](book-src/REPRODUCAO_2024.md).

## Conteúdo

- `index.html` — observatório interativo (dashboard, mapa, índices, cruzamentos), arquivo único e autocontido (funciona offline, exceto os tiles do mapa).
- `CRF-GO_Livro_Formacao_Farmaceutica_GO.pdf` — livro completo, também embutido no `index.html`.
- `logo.svg` — logo vetorizada do CRF-GO.

## Fontes de dados

Censo da Educação Superior 2025 (INEP/MEC); ENADE/CPC 2023 (INEP/MEC, sem ciclo mais novo); definições do [Observatório Nacional da Formação Farmacêutica](https://esidiao.github.io/observatorio-formacao-farmaceutica/); IBGE (estimativa 2026); SES-GO (Plano Diretor de Regionalização); CNES/DATASUS (mai/2026); Programa Farmácia Popular (out/2026 e jun/2026); e-MEC (jun/2026); CRF-GO (2020, 2024).

## Licença

© 2026 Edson Sidião de Souza Júnior. Todos os direitos reservados. Dados primários de fontes oficiais públicas; tratamento, indicadores e análise são obra autoral original.
