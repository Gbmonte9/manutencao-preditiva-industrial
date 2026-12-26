# Descrição do Projeto — Manutenção Preditiva Industrial (Iane – Indústria de Alimentos)

## Visão geral
Projeto acadêmico de extensão da Estácio (em parceria com a **Iane – Indústria de Alimentos**) voltado ao desenvolvimento de um pipeline de Big Data e machine learning para classificar o nível de risco de falha (`nivel_risco`: `Normal`, `Atenção` e `Crítico`) em equipamentos industriais.

## Problema de negócio
Paradas não planejadas e baixa previsibilidade de falhas impactam a continuidade das linhas produtivas e os custos operacionais. A solução busca apoiar a manutenção e o PCP na priorização de intervenções antes da quebra.

## Dados e modelagem (baseline)
- **Fontes principais:** `sensores.csv` (175.200 registros horários), `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`.
- **Modelo baseline:** Random Forest (`data/processado/metricas_baseline_rf.json`) treinado com 140.160 linhas e avaliado em 35.040 linhas usando 8 features (`temperatura_c`, `vibracao_mm_s`, `pressao_bar`, `corrente_a`, `rotacao_rpm`, `temp_media_24h`, `vib_media_24h`, `delta_temp_24h`).
- **Métricas de referência:** acurácia global de 99,90% (`0.9990`) e macro F1 de 97,78% (`0.9778`), com atenção ao desbalanceamento entre classes (`Normal` = 34.262, `Crítico` = 446, `Atenção` = 332 no teste).

## Arquitetura, operação e testes
- **Execução e ambiente:** pipeline em Python com suporte a `docker-compose.yml` e guia de operação em `docs/Operacoes/guia_operacao_iane.md`.
- **Validação:** suíte `pytest` registrada em `docs/evidencias/pytest_report.txt` (3/3 testes passando em 11,51s).
- **Higiene do repositório:** `.gitignore` configurado para evitar o versionamento de `.venv/`, `.idea/workspace.xml`, `__pycache__/` e partições volumosas de `sensores_limpos.parquet`.

## Equipe e papéis
- **Gabriel Rodrigues Monte:** Scrum Master, arquitetura do pipeline, Docker, `pytest`, higiene Git e documentação.
- **Danilo da Silva Souza:** Análise exploratória de dados, investigação de padrões e requisitos.
- **Carolina Morais da Silva:** Pesquisa em Big Data, avaliação de datasets, limpeza e preparação de dados.
- **Mateus Gomes Teixeira:** Documentação, slides de apresentação e apoio em Python.
- **Juarez Dorielvys Alves Souto:** Desenvolvimento e revisão das entregas.

## Status e limitações atuais
- Pipeline e documentação base consolidados até a Etapa 4 na branch `gabriel-anotacoes-mkdown` (commits `4db2fe1` e `30c6d86`).
- Sem validação operacional em linha de produção real da Iane dentro do escopo atual; avaliação formal do parceiro e fechamento da Etapa 5 em andamento.