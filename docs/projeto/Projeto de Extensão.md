# 📊 Projeto de Extensão — Manutenção Preditiva Industrial

> [!info] Informações gerais  
> **Disciplina:** Tópicos de Big Data em Python  
> **Código:** VIV0197/15116349  
> **Período:** 2026.2  
> **Turma:** 3001 — Ao Vivo  
> **Instituição:** Estácio de Sá  
> **Tema:** Manutenção Preditiva Industrial  
> **Empresa parceira:** Iane – Indústria de Alimentos  
> **Área:** Big Data  
> **Tecnologia principal:** Python  
> **Branch / base técnica:** `gabriel-anotacoes-mkdown` (`4db2fe1` e `30c6d86`)  
> **Status:** 🟡 Encerramento da Etapa 5 (base técnica concluída; pendências externas/documentais)

---

## 👥 1. Equipe

### Scrum Master / Representante

**Gabriel Rodrigues Monte**  
Matrícula: `202408303971`  
E-mail: 202408303971@alunos.estacio.br

### Integrantes

|Nome|Matrícula|Frente principal|
|---|---|---|
|Gabriel Rodrigues Monte|202408303971|Scrum Master, pipeline Python, Docker, `pytest`, Git e documentação|
|Danilo da Silva Souza|202509046966|Análise exploratória, padrões e requisitos|
|Carolina Morais da Silva|202408302321|Pesquisa em Big Data, avaliação de datasets e limpeza|
|Mateus Gomes Teixeira|202309302454|Documentação, slides e apoio em Python|
|Juarez Dorielvys Alves Souto|202302376746|Desenvolvimento e revisão das entregas|

**Quantidade de integrantes:** 5/5

> [!success] Situação da equipe  
> Equipe formada com 5 integrantes e Gabriel Rodrigues Monte como Scrum Master/representante.

---

# 🏢 2. Empresa Parceira

## Iane – Indústria de Alimentos

**Site:** [https://iane.ind.br/](https://iane.ind.br/)

A empresa parceira do projeto é a **Iane – Indústria de Alimentos**, selecionada após reavaliação da opção inicial (B. Braun) por oferecer contexto industrial aderente à manutenção preditiva.

### Situação da parceria

✅ **Parceria/contato confirmado** *(Avaliação de Reação formal pendente de registro final na Etapa 5).*

---

# 🏭 3. Ramo de Atuação

**Ramo:** Indústria alimentícia.

### Processo relacionado ao projeto

**Linha de produção / manutenção dos equipamentos.**

---

# 🔧 4. Problema a Ser Resolvido

## Gargalo de dados

> **As máquinas da linha de produção geram dados de operação, paradas e manutenção; sua consolidação e modelagem apoiam a antecipação de falhas e a redução de paradas não planejadas.**

### Problema central

Classificar o nível de risco de falha (`nivel_risco`: `Normal`, `Atenção` e `Crítico`) a partir de telemetria e histórico operacional para subsidiar priorização preventiva.

---

# 🏭 5. Processo Afetado

> **Linha de produção e atividade de manutenção dos equipamentos da Iane – Indústria de Alimentos.**

---

# 📊 6. Dados Envolvidos

Fontes consolidadas no projeto:
- `sensores.csv` (175.200 registros horários: temperatura, vibração, pressão, corrente, rotação e derivadas de 24h);
- `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`;
- `data/processado/metricas_baseline_rf.json` (métricas do baseline em Random Forest).

---

# 🧠 7. Hipótese Inicial

> **Variáveis operacionais e janelas temporais de sensores (24h) carregam sinal suficiente para classificar `nivel_risco` com desempenho consistente em um baseline supervisionado.**

### Hipótese relacionada ao Big Data

Aderência confirmada no recorte de volume horário (`sensores.csv` com 175.200 linhas) e variedade de tabelas operacionais, com necessidade de governança de armazenamento para não versionar artefatos pesados no Git.

---

# 🎯 8. Objetivo Inicial

## Objetivo geral

> **Entregar um pipeline reprodutível de Big Data e manutenção preditiva em Python, testado e documentado, para apoiar a análise de risco de falha na Iane.**

### Objetivos específicos (executados)

- Consolidar e limpar bases operacionais e de sensores;
- Realizar análise exploratória e engenharia de features (`temperatura_c`, `vibracao_mm_s`, `pressao_bar`, `corrente_a`, `rotacao_rpm`, `temp_media_24h`, `vib_media_24h`, `delta_temp_24h`);
- Treinar e avaliar baseline Random Forest (140.160 treino / 35.040 teste; acurácia 99,90% e macro F1 97,78%);
- Validar execução com `docker-compose.yml` e `pytest` (`docs/evidencias/pytest_report.txt`, 3/3 em 11,51s);
- Documentar operação (`docs/Operacoes/guia_operacao_iane.md`) e entregas por etapa.

---

# 📋 9. Escopo do Projeto

## Escopo consolidado

### Dentro do escopo

- Tratamento de dados, EDA e consolidação em `base_ml_consolidada.csv`;
- Baseline de classificação em Random Forest (`metricas_baseline_rf.json`);
- Containerização (`docker-compose.yml`), testes automatizados (`pytest`) e guia operacional;
- Higiene de repositório (`.gitignore` bloqueando `.venv/`, caches e partições de `sensores_limpos.parquet`);
- Documentação acadêmica (Etapas 1 a 5) e apresentação final.

### Fora do escopo

- Manutenção física ou intervenção direta em máquinas reais;
- Deploy automatizado em produção na linha da Iane;
- Versionamento de datasets volumosos/binários no Git.

> [!warning] Observação  
> As métricas de baseline refletem avaliação offline (`Normal` = 34.262, `Crítico` = 446, `Atenção` = 332 no teste); não houve validação temporal/operacional em linha real dentro deste recorte.

---

# 🐍 10. Aplicação de Python

Pipeline em Python com reprodutibilidade via `docker-compose.yml` e testes em `pytest`.

### Bibliotecas e artefatos utilizados

- **Pandas / NumPy / Scikit-learn** (Random Forest baseline)
- **PySpark / Jupyter / Colab** (apoio exploratório e processamento conforme etapa)
- **Evidências:** `docs/evidencias/pytest_report.txt`, `docs/Operacoes/guia_operacao_iane.md`, `data/processado/metricas_baseline_rf.json`

---

# 📈 11. Big Data — 5 Vs

- **Volume:** 175.200 registros horários em `sensores.csv` (140.160 treino / 35.040 teste no baseline).
- **Velocidade:** série horária no recorte atual; monitoramento contínuo em linha fica como evolução.
- **Variedade:** telemetria, máquinas, paradas, manutenções e falhas.
- **Veracidade:** limpeza, validação por `pytest` e atenção ao desbalanceamento de classes.
- **Valor:** priorização de risco (`Normal`, `Atenção`, `Crítico`) e redução de histórico Git de 307,98 MiB para 10,14 KiB após limpeza.

---

# 📅 12. Cronograma

**Status:** Concluído até a Etapa 4 no código/testes; Etapa 5 em fechamento documental (Semana 16).

### Etapas

- [x] Confirmar informações da empresa e validar problema;
- [x] Levantar e consolidar datasets (`sensores.csv`, `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv`, `base_ml_consolidada.csv`);
- [x] Desenvolver e avaliar baseline Random Forest (`metricas_baseline_rf.json`);
- [x] Validar `docker-compose.yml`, `pytest` (3/3) e `docs/Operacoes/guia_operacao_iane.md`;
- [x] Higienizar repositório (`.gitignore` e branch `gabriel-anotacoes-mkdown` em `30c6d86`);
- [ ] Registrar Avaliação de Reação formal da Iane;
- [ ] Confirmar relatos individuais da equipe e anexos finais da apresentação;
- [ ] Realizar revisão/merge do PR e submissão final na Estácio.

---

# ✅ 13. Checklist do Projeto

|Elemento|Situação|
|---|---|
|👥 Equipe|✅ Concluído|
|🏢 Empresa parceira|✅ Parceria confirmada (feedback final pendente)|
|🔧 Problema|✅ Concluído|
|🏭 Processo afetado|✅ Concluído|
|📊 Dados envolvidos|✅ Concluído|
|🧠 Hipótese|✅ Concluído|
|🎯 Objetivo|✅ Concluído|
|📋 Escopo|✅ Consolidado|
|🧪 Testes e operação|✅ Concluído (`pytest` 3/3 + guia)|
|📄 Etapa 5 / Apresentação|🟡 Em fechamento|

---

# 🚀 14. Próximos Passos

- [ ] Colar e validar a Avaliação de Reação da **Iane – Indústria de Alimentos** em `docs/entregaveis-do-projeto/1. MODELO PRENCHIDO DA ETAPA 5.md`;
- [ ] Revisar os relatos individuais com Danilo, Carolina, Mateus e Juarez;
- [ ] Anexar links/slides da apresentação final e fazer commit/push final na branch;
- [ ] Enviar o link/comprovante conforme o fluxo da Estácio e do PR do grupo.

---

# 📌 15. Resumo do Projeto

**Tema:** Manutenção Preditiva Industrial  
**Empresa parceira:** Iane – Indústria de Alimentos  
**Ramo:** Indústria alimentícia  
**Processo afetado:** Linha de produção / manutenção de equipamentos  
**Área:** Big Data  
**Tecnologia principal:** Python  
**Baseline:** Random Forest (`nivel_risco`, 8 features — acurácia 99,90%, macro F1 97,78%)  
**Status:** 🟡 Encerramento da Etapa 5 (base técnica concluída; pendências externas/documentais).