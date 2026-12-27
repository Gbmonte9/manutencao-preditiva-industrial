# 👥 Divisão de Responsabilidades da Equipe

---

## **Papéis e Atribuições**

### 👨‍💻 **Gabriel Rodrigues Monte — Scrum Master / Desenvolvimento e Infraestrutura**
Atuou na organização geral do projeto, no acompanhamento do cronograma e no desenvolvimento da solução em Python, com apoio de Mateus e dos demais integrantes.

**Principais atividades:**
- Organizar e acompanhar tarefas, prazos e entregas do grupo.
- Liderar a arquitetura do pipeline em Python e a integração dos módulos.
- Configurar `docker-compose.yml`, testes `pytest` (`docs/evidencias/pytest_report.txt`) e guia operacional (`docs/Operacoes/guia_operacao_iane.md`).
- Manter a higiene do repositório Git (`.gitignore`, remoção de artefatos pesados e sincronização da branch `gabriel-anotacoes-mkdown` até o commit `30c6d86`).
- Apoiar a documentação técnica e a revisão final.

---

### 📊 **Carolina Morais da Silva — Dados e Pesquisa**
Responsável pela frente de Big Data, avaliação de fontes e preparação dos dados do projeto.

**Principais atividades:**
- Pesquisar abordagens de Big Data aplicadas à manutenção preditiva.
- Avaliar a origem, qualidade e estrutura dos *datasets* (`sensores.csv`, `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`).
- Executar limpeza e preparação dos dados para modelagem.
- Documentar fontes e restrições de dados.

---

### 📈 **Danilo da Silva Souza — Análise de Dados**
Responsável pela análise exploratória e pela investigação de padrões associados a falhas operacionais.

**Principais atividades:**
- Conduzir EDA e investigar estatísticas dos *datasets*.
- Identificar padrões, inconsistências e requisitos ligados a `nivel_risco`.
- Apoiar protótipos de análise e leitura dos resultados do baseline (`metricas_baseline_rf.json`).
- Compartilhar achados com o grupo para decisão técnica.

---

### 📄 **Mateus Gomes Teixeira — Documentação, Apresentação e Apoio ao Desenvolvimento**
Responsável pela organização documental, materiais de apresentação e apoio em código.

**Principais atividades:**
- Consolidar documentos solicitados pela Estácio e registrar decisões do projeto.
- Estruturar slides, roteiro e ensaios da apresentação final.
- Apoiar o desenvolvimento em Python e a revisão cruzada de textos.

---

### 🛠️ **Juarez Dorielvys Alves Souto — Desenvolvimento e Revisão**
Integrante da equipe no apoio técnico e na conferência das entregas.

**Principais atividades:**
- Colaborar no desenvolvimento e na validação de tarefas do grupo.
- Revisar documentação, evidências e consistência das entregas antes do fechamento.

---

## 🎯 **Fluxo de Trabalho Integrado**
- **Planejamento e acompanhamento:** organização das etapas em quadro/Kanban com checkpoints semanais até a Semana 16.
- **Versionamento e higiene:** alterações desenvolvidas em branches/commits descritivos, com `.gitignore` ativo para bloquear `.venv/`, caches e partições pesadas de Parquet.
- **Qualidade e operação:** validação via `pytest` e `docker-compose.yml`, mantendo métricas de referência em `data/processado/metricas_baseline_rf.json`.
- **Encerramento:** revisão conjunta do PR/branch, coleta da Avaliação de Reação da **Iane – Indústria de Alimentos** e conferência dos relatos individuais para a Etapa 5.