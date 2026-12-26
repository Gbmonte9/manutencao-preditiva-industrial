# Manutenção Preditiva Industrial — Iane – Indústria de Alimentos

Projeto de Extensão — Tópicos de Big Data em Python (Estácio, turma 3001).

## Objetivo

Classificar o nível de risco de falha (`nivel_risco`: `Normal`, `Atenção` e `Crítico`) em equipamentos industriais por meio de um pipeline reprodutível em Python e baseline de Machine Learning.

## Status

🟢 Projeto acadêmico concluído no escopo técnico (Etapa 5 em fase final de revisão interna da equipe; sem retorno formal da Iane – Indústria de Alimentos, tratado como estudo de caso acadêmico para a Estácio).

## Equipe

- **Gabriel Rodrigues Monte** — Scrum Master, pipeline Python, Docker, `pytest`, Git e documentação
- **Danilo da Silva Souza** — Análise exploratória, padrões e requisitos
- **Carolina Morais da Silva** — Pesquisa em Big Data, avaliação de datasets e limpeza
- **Mateus Gomes Teixeira** — Documentação, slides e apoio em Python
- **Juarez Dorielvys Alves Souto** — Desenvolvimento e revisão das entregas

## Dados, baseline e validação

- **Fontes:** `sensores.csv` (175.200 registros horários), `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`.
- **Modelo de referência:** Random Forest em `data/processado/metricas_baseline_rf.json` (8 features, 99,90% de acurácia e 97,78% de macro F1 na avaliação offline).
- **Operação e testes:** `docker-compose.yml`, `docs/Operacoes/guia_operacao_iane.md` e `pytest` em `docs/evidencias/pytest_report.txt` (3/3 passando em 11,51s).

## Tecnologias

- Python 3.10 + Temurin-11 JDK (via `Dockerfile` / `docker-compose.yml`)
- Pandas, NumPy, Matplotlib, Scikit-learn
- PySpark (apoio conforme necessidade)
- `pytest` e `.gitignore` (bloqueando `.venv/`, caches e partições de `sensores_limpos.parquet`)

## Documentação e pendências

- Documentação consolidada em `docs/projeto/` e `docs/entregaveis-do-projeto/1. MODELO PRENCHIDO DA ETAPA 5.md`.
- Pendências para envio final: Avaliação de Reação formal da **Iane – Indústria de Alimentos**, confirmação dos relatos individuais e anexos finais da apresentação.
