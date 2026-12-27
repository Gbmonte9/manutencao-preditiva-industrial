# Manual de Uso — Pipeline de Manutenção Preditiva Industrial

Guia rápido para subir o ambiente, validar os testes e inspecionar o modelo baseline do estudo de caso acadêmico Iane – Indústria de Alimentos (Estácio — Tópicos de Big Data em Python, turma 3001).

---

## 1. Pré-requisitos

- Opção recomendada: Docker e Docker Compose instalados (o container já empacota Python 3.10 e Temurin-11 JDK).
- Opção local: Python 3.10+ com ambiente virtual (.venv/ não versionado) e dependências instaladas.
- Bases de dados na pasta data/: sensores.csv (175.200 registros horários), maquinas.csv, paradas.csv, manutencoes.csv, falhas.csv e base_ml_consolidada.csv.

---

## 2. Como executar o projeto e os testes

### Passo 1 — Clonar o repositório (branch main)

git clone https://github.com/Gbmonte9/manutencao-preditiva-industrial.git
cd manutencao-preditiva-industrial

(A versão final consolidada encontra-se na branch main. O histórico de desenvolvimento e documentação intermediária pode ser consultado na branch develop.)

### Passo 2 — Subir e monitorar o ambiente com Docker

docker-compose up --build -d
docker-compose ps

- Para acompanhar os logs em tempo real: docker-compose logs -f
- Para encerrar o ambiente: docker-compose down

### Passo 3 — Executar a suíte de testes (pytest)

Dentro do container ou no ambiente virtual local (.venv/):

pytest -v

- No Linux/macOS (fora do Docker): source .venv/bin/activate && pytest -v
- No Windows PowerShell (fora do Docker): .venv\Scripts\Activate.ps1; pytest -v
- Referência atual: 3/3 testes passando em 11,51s.
- Para ler o relatório salvo em evidência: cat docs/evidencias/pytest_report.txt

---

## 3. Como conferir os resultados do modelo

Para inspecionar rapidamente as métricas pelo terminal:

cat data/processado/metricas_baseline_rf.json

As métricas do baseline (Random Forest para classificação de nivel_risco) são:

| Métrica / Classe | Valor de referência (offline) | Suporte (teste) |
| :--- | :---: | :---: |
| Acurácia global | 99,90% (0.9990) | 35.040 |
| Macro F1-score | 97,78% (0.9778) | 35.040 |
| Classe Normal | F1 99,97% | 34.262 |
| Classe Crítico | F1 98,66% | 446 |
| Classe Atenção | F1 94,72% | 332 |

- Features utilizadas (8): temperatura_c, vibracao_mm_s, pressao_bar, corrente_a, rotacao_rpm, temp_media_24h, vib_media_24h e delta_temp_24h.
- Particionamento: 140.160 registros de treino e 35.040 de teste (175.200 no total).

---

## 4. Boas práticas e higiene do repositório

Para manter o projeto leve e fácil de reproduzir:

- Não versione .venv/, caches (__pycache__/, .pytest_cache/) nem partições pesadas de sensores_limpos.parquet (já protegidos pelo .gitignore).
- Para rotinas operacionais detalhadas e contexto da arquitetura, consulte docs/Operacoes/guia_operacao_iane.md.

---

## 5. Limitações conhecidas

- Avaliação offline: o pipeline foi validado sobre histórico consolidado, sem validação temporal em linha de produção real da Iane – Indústria de Alimentos.
- Desbalanceamento de classes: a classe Normal representa 97,78% do conjunto de teste; por isso, avalie sempre precision, recall e F1 das classes Atenção e Crítico em vez de olhar apenas a acurácia global.

---

## 6. Documentação relacionada

- README.md — Visão geral e status da entrega.
- docs/Operacoes/guia_operacao_iane.md — Guia operacional completo.
- docs/entregaveis-do-projeto/1. MODELO PRENCHIDO DA ETAPA 5.md — Fechamento acadêmico da Etapa 5.