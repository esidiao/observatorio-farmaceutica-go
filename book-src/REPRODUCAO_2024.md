# Reprodução da edição de julho/2026 (Censo 2024)

Gerado por `book-src/conferir_2024.py` a partir dos microdados de 2024, pelo mesmo código que
calcula 2025 (`dados_go.py`).

**60 itens reproduzidos exatamente; 2 não reproduzidos.**

## Não reproduzidos

| Item | Publicado | Recalculado |
|---|---|---|
| ICON-deserto (0,76 publicado) | 0.76 | 0.77 |
| ISO (0,77) = farmacêuticos CNES ÷ vagas, como descrito | 0.77 | 0.38 |

- **ICON-deserto**: 76% não sai de nenhuma competência recente da Farmácia Popular (jun/2026 dá 77,2%;
  dez/2025 dá 76,6%). A edição 2025 usa a lista municipal de jun/2026 e declara isso.
- **ISO**: 0,77 não é a razão descrita (3.408 ÷ 8.887 = 0,38). Corresponde ao valor antigo 0,35
  multiplicado por 19.589 ÷ 8.887. A edição 2025 não recalcula o ISO.

## Reproduzidos, mas com erro de definição na edição publicada

Estes números saem da fórmula usada, e a fórmula não diz o que o texto dizia. A edição 2025 corrige.

1. **"90,6% das vagas sem ciclo ENADE 2023"**: o numerador "831 vagas avaliadas" é o número de
   **concluintes participantes** do ENADE (pessoas). Somando as vagas dos 29 cursos com resultado,
   são 6.004 de 8.887 vagas, e o percentual sem avaliação em 2024 é **32,4%**.
2. **"Oferta presencial em 75 municípios"**: 75 inclui polos EaD. Com curso presencial eram **19**.
3. **"93,1% privadas / 613 vagas públicas"**: 6,9% é a parcela pública das vagas **presenciais**
   (502 de 7.247). Sobre o total, as públicas são 502 de 8.887 (5,6%); 613 não existe no Censo.
4. **"67 IES sob 35 mantenedoras"**: 67 conta toda instituição com algum registro (inclusive só polo);
   as 35 mantenedoras são das 36 instituições com vaga.
5. **"1.281 IES no Brasil"**: é a soma por UF; instituições distintas eram **632**.
6. **CR2/CR10/HHI** são calculados sobre vagas presenciais, e o texto os apresentava sobre o total;
   o mesmo vale para os "57,7% do total" do Quadro 5.1 e os "15,3%" da maior instituição.
7. **Perfil discente** atribuído ao questionário do ENADE: os quatro percentuais vêm do Censo.
8. **"Mediana regional"** na Figura 10.0: os valores são a densidade agregada de cada região.
9. **IAF** (Observatório Nacional): usa os mesmos participantes do ENADE como "vagas avaliadas".
   Com as vagas dos cursos avaliados, o IAF de Goiás em 2024 seria 53.7 (não 30,0).
10. **Conceito ENADE 2,48** (Goiás) não se reproduz pela planilha do CPC (ENADE contínuo ponderado:
    1.97); vem de `etl/qualidade_uf.csv` do observatório nacional e foi mantido.
11. A **planilha Excel** baixada pelo painel ainda trazia os números da edição e-MEC (19.589 vagas).
