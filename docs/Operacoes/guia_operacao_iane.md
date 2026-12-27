# Guia Rápido de Operação — Sistema de Manutenção Preditiva

**Parceiro:** Iane – Indústria de Alimentos  
**Versão:** 1.0 (Etapa 4 — Homologação e Implantação)

## 1. Pré-requisitos

- **Docker** e **Docker Compose** instalados na máquina ou servidor.
- Repositório do projeto clonado localmente (`manutencao-preditiva-industrial`).
- Dados de telemetria e cadastro disponíveis na pasta `data/base_sintetica_manutencao_preditiva/` (arquivos `.csv`).

## 2. Como executar o pipeline completo

Abra o terminal na raiz do projeto e execute cada etapa em sequência:

```bash
# 1. Análise exploratória (gera o gráfico EDA)
docker compose run --rm app python src/01_analise_exploratoria.py

# 2. Limpeza e tratamento dos dados (gera sensores_limpos.parquet)
docker compose run --rm app python src/02_limpeza_tratamento.py

# 3. Engenharia de atributos (gera base_ml_consolidada.csv)
docker compose run --rm app python src/03_feature_engineering.py

# 4. Treinamento e avaliação do modelo baseline (gera metricas_baseline_rf.json)
docker compose run --rm app python src/04_treinamento_modelo.py
```

## 3. Como rodar os testes automatizados
Para validar que o ambiente e as funções estão íntegros após qualquer atualização:

Bash
docker compose run --rm app sh -c "pip install -q --disable-pip-version-check pytest && pytest -v --tb=short"
A evidência da execução homologada fica registrada em [suspicious link removed].

## 4. Onde consultar os resultados
Gráfico de análise exploratória: [suspicious link removed]

Métricas do modelo baseline: ../../data/processado/metricas_baseline_rf.json

Bases intermediárias (geradas localmente): ../../data/processado/sensores_limpos.parquet/ e ../../data/processado/base_ml_consolidada.csv

## 5. Observação importante de uso (Limitações atuais)
O modelo atual (Random Forest baseline) foi validado em ambiente controlado/containerizado e não deve atuar diretamente em CLPs, atuadores ou sistemas de parada automática sem antes passar por validação temporal estrita (anti-leakage) com dados históricos em produção real.