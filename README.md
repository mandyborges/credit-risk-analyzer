<p align="center">
  <a href="README.md">🇧🇷 Português</a> · <a href="docs/README.en.md">🇺🇸 English</a> · <a href="docs/README.es.md">🇪🇸 Español</a>
</p>

# Credit Risk Analyzer ♡

![Python](https://img.shields.io/badge/Python-171017?style=flat-square&logo=python&logoColor=FF4695) ![Streamlit](https://img.shields.io/badge/Streamlit-171017?style=flat-square&logo=streamlit&logoColor=FF4695) ![scikit-learn](https://img.shields.io/badge/scikit--learn-171017?style=flat-square&logo=scikitlearn&logoColor=FF4695)

Projeto educacional de ciência de dados: simulador interativo de risco de crédito com regressão logística e interface rosa e preta. Desenvolvido para estudar o fluxo de geração de dados, engenharia de atributos, treinamento, avaliação e visualização.

> **Atenção:** Os dados são integralmente sintéticos, sem relação com clientes reais ou com qualquer empregador. As probabilidades e métricas não são adequadas para concessão de crédito nem representam estimativas reais de inadimplência.

## Funcionalidades

- Simulador de perfis fictícios com renda, comprometimento mensal e atrasos.
- Probabilidade de inadimplência fictícia e gráfico interativo.
- Curva ROC, matriz de confusão, acurácia, precisão e recall.
- Visualização e exportação da base sintética com 2.000 registros.
- Testes automatizados via GitHub Actions.

## Metodologia

A base é gerada com NumPy (semente 42). A classe alvo é sorteada a partir de uma função logística arbitrária de comprometimento de renda e número de atrasos. A renda isolada não é uma variável do modelo; serve para calcular a proporção de dívida. Os dados são divididos em treino (75%) e teste (25%) com estratificação. A padronização é ajustada apenas no treino dentro de um pipeline. O classificador é uma regressão logística, com limiar didático de 0,5 na avaliação.

## Resultados de uma execução local

| Métrica | Valor |
|---|---:|
| Acurácia | 0,754 |
| ROC-AUC | 0,828 |
| Precisão | 0,736 |
| Recall | 0,726 |

Conjunto de teste: 500 registros. A matriz de confusão foi `[[210, 60], [63, 167]]` (linhas: classe real; colunas: classe prevista; ordem 0, 1). Os resultados podem variar ligeiramente entre versões das bibliotecas. Desempenho sintético não significa validade no mundo real.

## Como executar

Recomendação: Python 3.11. Na pasta do projeto, abra o PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Abra o endereço local informado pelo Streamlit. Para testar:

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest -q
```

## Estrutura

```text
credit-risk-analyzer/
├── .github/workflows/tests.yml
├── .streamlit/config.toml
├── docs/                 # Documentação em inglês e espanhol
├── src/model.py          # Dados, treinamento e simulação
├── tests/test_model.py   # Testes do modelo
├── app.py                # Aplicação Streamlit
├── requirements.txt
├── .gitignore
└── README.md
```

## Publicação

Para uma demonstração online, publique os arquivos em um repositório GitHub e acesse [Streamlit Community Cloud](https://share.streamlit.io/). Escolha o repositório, a branch `main` e o arquivo `app.py`. Não são necessárias chaves de API. A interface da aplicação está em português.

## Próximas etapas

Estudar bases públicas, comparar modelos, investigar calibração e estabilidade, documentar limitações e criar uma validação mais realista. Nenhuma utilização em decisões reais é proposta.

## Referências

- [Scikit-learn — Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression)
- [Streamlit — Deployment](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)

Portfólio de Amanda Borges · [GitHub](https://github.com/mandyborges)
