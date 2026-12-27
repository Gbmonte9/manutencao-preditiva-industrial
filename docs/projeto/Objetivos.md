### **Objetivo Geral do Projeto**
Desenvolver uma solução em Python baseada em Big Data para a análise e previsão de falhas na manutenção preditiva industrial da **Iane – Indústria de Alimentos**, estruturando o repositório, os dados e a documentação acadêmica da Estácio.

> **Status do registro:** Checkpoint inicial da **Etapa 1** (meta de **05/09**), mantido como histórico e atualizado com o fechamento até a **Etapa 5** na branch `gabriel-anotacoes-mkdown` (commits `4db2fe1` e `30c6d86`).

---

> ⚠️ **Aviso Importante para toda a Equipe:**
>
> * **Comunicação Ativa:** Manter alinhamento contínuo no grupo do projeto para revisão final da Etapa 5, coleta da Avaliação de Reação e conferência dos relatos individuais.
> * **Participação no Git:** Registrar contribuições em commits descritivos, respeitando o `.gitignore` para não versionar `.venv/`, caches ou partições pesadas de `sensores_limpos.parquet`.
>
> **Organização de Pastas no Repositório (histórico + estrutura atual):**
> * `pesquisas/` → Referência principal: **Carolina Morais da Silva**
> * `reunioes/` → Referência principal: **Gabriel Rodrigues Monte** e **Mateus Gomes Teixeira**
> * `projetos-e-requisitos/` → Referência principal: **Danilo da Silva Souza**
> * `apresentacao/` → Referência principal: **Mateus Gomes Teixeira**
> * `docs/entregaveis-do-projeto/`, `docs/Operacoes/guia_operacao_iane.md` e `docs/evidencias/pytest_report.txt` → Consolidação técnica, operação e testes (`docker-compose.yml` e `pytest`)
> * Revisão e apoio transversal → **Juarez Dorielvys Alves Souto**

---

### **Metas Locais — Checkpoint Inicial (05/09) e Estado Consolidado**

#### 👨‍💻 **Gabriel Rodrigues Monte — Scrum Master / Desenvolvimento**
- **Meta inicial (05/09):** Estruturar o repositório, arquitetura no GitHub, Kanban e distribuição inicial de tarefas.
- **Estado consolidado:** Pipeline em Python entregue, `docker-compose.yml` configurado, `pytest` validado (3/3 em 11,51s), `docs/Operacoes/guia_operacao_iane.md` publicado e histórico higienizado com `.gitignore`.

#### 📊 **Carolina Morais da Silva — Dados e Pesquisa**
- **Meta inicial (05/09):** Mapear referências de Big Data em manutenção preditiva e 2–3 opções de *datasets*.
- **Estado consolidado:** Fontes consolidadas (`sensores.csv` com 175.200 registros horários, `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`) com limpeza e preparação concluídas.

#### 📈 **Danilo da Silva Souza — Análise de Dados**
- **Meta inicial (05/09):** Preparar ambiente Python (Jupyter/Colab, Pandas, NumPy) e planejar EDA inicial.
- **Estado consolidado:** Padrões e requisitos mapeados para `nivel_risco`, apoiando o baseline Random Forest (`data/processado/metricas_baseline_rf.json` — acurácia 99,90%, macro F1 97,78% com 8 features).

#### 📄 **Mateus Gomes Teixeira — Documentação, Apresentação e Apoio ao Desenvolvimento**
- **Meta inicial (05/09):** Consolidar documentos exigidos pela faculdade, atas e base de slides.
- **Estado consolidado:** Documentação por etapas organizada e base pronta para o fechamento da apresentação final e anexos da Etapa 5.

#### 🛠️ **Juarez Dorielvys Alves Souto — Desenvolvimento e Revisão**
- **Contribuição registrada:** Apoio técnico e revisão das entregas do grupo até o encerramento da Etapa 5.