# 📋 Etapa 1 — Dados do Grupo e Parceiro Externo

## Tópicos de Big Data em Python

**Disciplina:** Tópicos de Big Data em Python  
**Turma:** VIV0197/15116349 — 2026.2 AO VIVO 3001  
**Registro:** Histórico da Etapa 1 (atualizado com a consolidação da equipe, parceiro e base técnica até a Etapa 5)

---

## 👥 1. Dados do Grupo

**Nome do Representante (Scrum Master):**  
Gabriel Rodrigues Monte

**E-mail do Representante:**  
[gabrielmonte485@gmail.com](mailto:gabrielmonte485@gmail.com) *(institucional: 202408303971@alunos.estacio.br)*

**Integrantes:**

1. Gabriel Rodrigues Monte — Matrícula: 202408303971
2. Danilo da Silva Souza — Matrícula: 202509046966
3. Carolina Morais da Silva — Matrícula: 202408302321
4. Mateus Gomes Teixeira — Matrícula: 202309302454
5. Juarez Dorielvys Alves Souto — Matrícula: 202302376746

**Quantidade de integrantes:** 5

---

# 🏢 2. Parceiro Externo

**Nome da Empresa / Parceiro Externo:**  
Iane – Indústria de Alimentos ([https://iane.ind.br/](https://iane.ind.br/))

**Ramo de Atuação:**  
Indústria alimentícia.

> **Observação:** A B. Braun foi considerada inicialmente na Etapa 1, mas substituída após reavaliação pela **Iane – Indústria de Alimentos**, que apresentou contexto industrial aderente à manutenção preditiva.

---

# 🔎 3. Problema / Gargalo de Dados

**Problema inicial (consolidado):**

> Paradas não planejadas e baixa previsibilidade de falhas em equipamentos industriais da Iane – Indústria de Alimentos, exigindo consolidação e modelagem de dados operacionais para classificar `nivel_risco` (`Normal`, `Atenção` e `Crítico`).

---

# ⚙️ 4. Processo Afetado

**Linha de produção e atividade de manutenção dos equipamentos da Iane – Indústria de Alimentos.**

---

# 📊 5. Dados Envolvidos

Bases consolidadas no projeto:

- `sensores.csv` (175.200 registros horários);
- `maquinas.csv`;
- `paradas.csv`;
- `manutencoes.csv`;
- `falhas.csv`;
- `base_ml_consolidada.csv` e `data/processado/metricas_baseline_rf.json`.

> Partições pesadas de `sensores_limpos.parquet`, `.venv/` e caches não são versionados no Git (`.gitignore` ativo).

---

# 💡 6. Hipótese Inicial

> A análise e o tratamento de dados de sensores, operação e manutenção permitem identificar padrões associados a falhas e apoiar a priorização preventiva.

---

# 🎯 7. Objetivo Inicial

> Estruturar um pipeline em Python baseado em Big Data e baseline de Machine Learning (Random Forest com 8 features: acurácia 99,90% e macro F1 97,78% no teste) para apoiar a manutenção preditiva da Iane.

---

# 📌 8. Escopo Inicial

### O que entra

- Consolidação, limpeza e análise exploratória dos dados;
- Pipeline em Python com baseline Random Forest (`metricas_baseline_rf.json`);
- Validação com `docker-compose.yml`, `pytest` (`docs/evidencias/pytest_report.txt`, 3/3 em 11,51s) e `docs/Operacoes/guia_operacao_iane.md`;
- Documentação acadêmica das etapas e apresentação final.

### O que não entra

- Correção física ou manutenção direta nos equipamentos;
- Alterações em sistemas ou linhas de produção da empresa;
- Deploy automatizado em produção na fábrica;
- Versionamento de artefatos binários/pesados no repositório.

---

# 📅 9. Cronograma Inicial de Contato

**Checkpoint inicial (Etapas 1–2):** contato com a parceira, reavaliação da B. Braun para a Iane – Indústria de Alimentos, formação completa da equipe (5/5) e definição do escopo de dados.

**Evolução até o encerramento (Etapas 3–5):** pipeline, testes e higiene Git consolidados na branch `gabriel-anotacoes-mkdown` (commits `4db2fe1` e `30c6d86`); fechamento da Etapa 5 pendente apenas da Avaliação de Reação formal, confirmação dos relatos individuais e anexos finais da apresentação.

---

# 📊 10. Situação Atual

**Status:** 🟢 Etapa 1 concluída e consolidada (projeto em fechamento da Etapa 5)

### Já definido

- Equipe completa (5/5) e Scrum Master definido;
- Parceiro externo confirmado: Iane – Indústria de Alimentos;
- Base de dados, baseline Random Forest, `docker-compose.yml`, `pytest` e `.gitignore` concluídos.

### Pendências de encerramento (Etapa 5)

- Registro da Avaliação de Reação formal da Iane;
- Confirmação dos relatos individuais da equipe;
- Anexos finais da apresentação e revisão/merge do PR.

---

# 📝 11. Observação sobre a Rubrica

A Etapa 1 atendeu aos critérios de formação da equipe (5 integrantes, Scrum Master e contato), parceiro real (Iane – Indústria de Alimentos) e problematização de dados com aderência a Big Data.

---

## 🎯 Ideia central do projeto

> **Transformar dados de sensores e manutenção industrial em classificação de risco e evidências reprodutíveis em Python, mantendo o repositório limpo e auditável.**