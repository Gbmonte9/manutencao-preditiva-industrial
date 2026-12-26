# Escopo do Projeto

## 🎯 Objetivo do escopo

Definir os limites do projeto de Manutenção Preditiva Industrial para a **Iane – Indústria de Alimentos**, registrando o que foi efetivamente executado pela equipe e o que permaneceu fora do escopo acadêmico.

## ✅ O que entrou no projeto (executado)

- Pesquisa sobre Big Data e manutenção preditiva aplicada à indústria;
- Estruturação e tratamento dos dados (`sensores.csv` com 175.200 registros horários, `maquinas.csv`, `paradas.csv`, `manutencoes.csv`, `falhas.csv` e `base_ml_consolidada.csv`);
- Análise exploratória e identificação de padrões ligados a `nivel_risco`;
- Pipeline em Python com classificação baseline em Random Forest (`data/processado/metricas_baseline_rf.json` — acurácia de 99,90% e macro F1 de 97,78% com 8 features);
- Validação técnica com `docker-compose.yml`, suíte `pytest` (`docs/evidencias/pytest_report.txt`) e guia operacional (`docs/Operacoes/guia_operacao_iane.md`);
- Higiene do repositório Git na branch `gabriel-anotacoes-mkdown` (commits `4db2fe1` e `30c6d86`, com `.gitignore` ativo);
- Documentação por etapas e apresentação final para a Estácio.

## ❌ O que não entra no projeto

- Manutenção física das máquinas ou correção de falhas em equipamentos reais;
- Alterações em equipamentos ou processos industriais da empresa;
- Deploy/implementação automatizada diretamente no ambiente de produção da **Iane – Indústria de Alimentos**;
- Acesso ou uso de dados confidenciais sem autorização;
- Desenvolvimento de um ERP/MES ou sistema industrial completo;
- Versionamento de artefatos binários/pesados no Git (`.venv/`, caches e partições de `sensores_limpos.parquet`).

## ⚠️ Situação atual

Escopo consolidado para o encerramento da **Etapa 5** (Semana 16). A base técnica e os testes estão concluídos; restam apenas o registro formal da Avaliação de Reação da **Iane – Indústria de Alimentos**, a confirmação dos relatos individuais da equipe (**Danilo da Silva Souza**, **Carolina Morais da Silva**, **Mateus Gomes Teixeira** e **Juarez Dorielvys Alves Souto**) e os anexos finais da apresentação.