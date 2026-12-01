
# 📊 Análise Exploratória de Dados — Olist

**Disciplina:** Ciência de Dados

**Professora:** Heloisa Guimarães

## 👥 Integrantes

1. Alisson Araújo — Frente 1
2. Ronald Guimarães — Frente 2
3. Giovane Ferreira — Frente 3
4. Artur Oliveira — Frente 4

## 📌 Sobre o projeto

O presente projeto, desenvolvido na disciplina de Ciência de Dados, utiliza o conjunto de dados da Olist, uma plataforma brasileira de comércio eletrônico, tendo como foco a Gerência de Experiência do Cliente.

O objetivo é investigar os fatores relacionados às avaliações negativas dos consumidores, comparando pedidos avaliados com notas 1 e 2 àqueles que receberam nota 5. Busca-se também analisar a relação entre os atrasos nas entregas e as avaliações dos clientes, além de identificar os principais problemas que podem afetar a experiência de compra.

Para isso, o projeto contempla etapas de limpeza, tratamento e transformação dos dados, seguidas de uma análise exploratória. Os resultados serão apresentados por meio de um painel interativo desenvolvido em Streamlit, permitindo uma visualização mais clara das informações e contribuindo para a tomada de decisões.

## 🛠️ Etapas desenvolvidas

###  Frente 1 — Limpeza e tratamento dos dados

Foram realizadas a leitura das bases, verificação de valores nulos, duplicatas, conversão de tipos, tratamento de datas e identificação de outliers.

**Arquivos:**
- `LimpaTrabalhoFinal.ipynb`
- 5 arquivos CSV tratados.

###  Frente 2 — Transformações e Feature Engineering

Foram realizadas a junção das tabelas, criação de novos atributos, codificação de dados categóricos, normalização MinMax, padronização Z-score e seleção de atributos.

**Arquivos:**
- `Frente2_Olist_Experiencia_Cliente.ipynb`
- `tabela_analitica_frente2.csv`
- `selecao_atributos_frente2.csv`
- `dicionario_colunas_frente2.csv`

### Frente 3 — Pipeline de Pré-processamento e Reprodutibilidade

Foi desenvolvido um pipeline para integrar os tratamentos realizados nas Frentes 1 e 2, permitindo executar as etapas de limpeza, junção das tabelas, criação de atributos e transformações de forma automatizada.

A função principal `preprocessar()` recebe os cinco conjuntos de dados originais da Olist e retorna uma tabela analítica preparada para análise.

Também foram implementados testes de validação e reprodutibilidade, utilizando a base completa e uma amostra de 100 pedidos, para verificar a consistência dos resultados e a ausência de pedidos duplicados.

**Arquivos:**
- `pipeline.ipynb`
- `tabela_analitica_final.csv`

**Arquivos auxiliares utilizados:**
- `Frente1/limpeza_pipeline.py`
- `Frente2/transformacoes_pipeline.py`
__________________________

###  Frente 4
__________________________

## 📁 Organização do repositório

- `Frente1/` — Notebook e dados tratados.
- `Frente2/` — Notebook e arquivos gerados.
- `Frente3/` — Pipeline de pré-processamento.
- `Frente4/` — Painel em Streamlit.
- `base_de_dados_originais/` — Bases originais da Olist.
- `dicionario_de_dados.pdf` — Dicionário de dados.
- `relatorio_final.pdf` — Relatório Final em formato PDF 
- `uso_de_ia.md` — Registro do uso de IA.
- `README.md` — Informações do projeto.

## Base de dados

[Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/data)

