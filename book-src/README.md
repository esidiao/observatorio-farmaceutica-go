# Fonte de geração da edição Censo 2025 (book-src)

Gera o livro (`../CRF-GO_Livro_Formacao_Farmaceutica_GO.pdf`) e o painel (`../index.html`).
**Rode tudo de dentro de `book-src/`.** As fontes da edição Censo 2024 estão preservadas em
`../edicoes/censo-2024/book-src/`.

## Dependências

```
pip install pandas openpyxl reportlab pypdf pillow matplotlib
```

Fontes: Georgia do Windows (`C:\Windows\Fonts\georgia*.ttf`).

## Do microdado ao produto

Os microdados não estão no repositório. Para 2025, o INEP publica sete tabelas; traduza-as antes
com `etl/censo2025_adaptador.py --origem <dados> --saida <dir> --rotulo FARMACIA` do repositório
`observatorio-formacao-farmaceutica` (aborta se os totais não fecharem). A planilha do CPC 2023 é
lida do caminho em `OBS_CPC_XLSX`.

```
python dados_go.py --ano 2024 --censo-dir <dir 2024> --saida numeros_2024.json
python dados_go.py --ano 2025 --censo-dir <dir 2025> --saida numeros_2025.json \
    --local-oferta <dados>/ces2025_microdados_tabela_local_oferta.csv
python conferir_2024.py      # prova que o método reproduz a edição anterior
python montar_data.py        # numeros -> current_data.json (o DATA do painel)
python build_charts.py
python build_charts2.py
python build_map.py
python build_edition_v2.py   # miolo + capa institucional -> ../CRF-GO_Livro_...pdf
python build_painel.py       # painel, planilha Excel e PDF embutidos -> ../index.html
```

Sem os microdados, dá para reconstruir livro e painel a partir dos `numeros_*.json` versionados
(comece em `montar_data.py`).

## Arquivos

| Arquivo | Papel |
|---|---|
| `dados_go.py` | Todo número que vem do Censo, e os índices das 27 UFs. |
| `insumos_externos.json` | O que não vem do Censo: população, Farmácia Popular, Conceito ENADE por UF. |
| `conferir_2024.py` / `REPRODUCAO_2024.md` | Reprodução da edição anterior e o que não reproduz. |
| `montar_data.py` | Monta o `DATA` (KPIs, índices, cruzamentos, regiões, municípios). |
| `book_numeros.py`, `formato.py` | Números formatados usados no texto; guardas que param o build se uma frase deixar de ser verdadeira. |
| `book_content.py` + `book_content_part2.py` | Texto do livro. **Edite aqui o texto**; os números entram por variável. |
| `build_edition_v2.py` | Composição 17×24 cm, sumário navegável, ficha catalográfica, capa. |
| `build_charts*.py`, `build_map.py` | Figuras e mapa. |
| `build_painel.py` | Parte do painel preservado de 2024 e troca textos, dados, Excel e PDF. |
| `book_with_cover_logo.pdf` | **Capa institucional preservada** (página 1) — nunca alterar. |

## Gotchas

- O sumário usa `doc.multiBuild()`; não trocar por `doc.build()`.
- Cabeçalho par/ímpar lê `toc._lastEntries` (ver comentário no código).
- O texto fixo do painel é trocado por correspondência exata: se mudar o painel de origem,
  `build_painel.py` para e diz qual trecho não encontrou.
