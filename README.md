
# 📊 Análise Exploratória de Dados — Olist

### 🛒 Gerência de Experiência do Cliente

Projeto desenvolvido na disciplina de **Ciência de Dados**, com foco na análise das avaliações dos consumidores da plataforma de comércio eletrônico Olist.

---

## 📌 Informações do projeto

| Informação | Descrição |
|---|---|
| **Disciplina** | Ciência de Dados |
| **Professora** | Heloisa Guimarães |
| **Base de dados** | Brazilian E-Commerce Public Dataset by Olist |
| **Tema** | Gerência de Experiência do Cliente |
| **Linguagem** | Python |
| **Bibliotecas principais** | Pandas e NumPy |
| **Visualização** | Streamlit (Frente 4) |

## 👥 Integrantes

| Integrante | Responsabilidade |
|---|---|
| Alisson Araújo | Frente 1 — Limpeza e tratamento dos dados |
| Ronald Guimarães | Frente 2 — Transformações e Feature Engineering |
| Giovane Ferreira | Frente 3 — Pipeline e reprodutibilidade |
| Artur Oliveira | Frente 4 — Visualização dos dados |

---

## 🎯 Sobre o projeto

O projeto utiliza dados reais de comércio eletrônico da Olist para investigar fatores relacionados à experiência dos consumidores, especialmente aqueles associados às avaliações negativas.

A proposta é compreender como aspectos como atrasos nas entregas, valores dos pedidos e características das compras podem estar relacionados à satisfação dos clientes.

Para isso, o trabalho foi dividido em quatro frentes, contemplando desde a preparação inicial dos dados até a construção de uma aplicação para visualização dos resultados.

### Perguntas que orientam a análise

1. Quais diferenças existem entre os pedidos avaliados com notas 1 e 2 e aqueles que receberam nota 5?
2. Até que ponto os atrasos nas entregas estão relacionados às avaliações negativas?
3. Quais ações a empresa poderia priorizar para reduzir as avaliações ruins?

A partir dessas questões, são realizadas etapas de limpeza, transformação, análise exploratória e visualização dos dados.

---

## 🛠️ Etapas desenvolvidas

### 🧹 Frente 1 — Limpeza e tratamento dos dados

A Frente 1 ficou responsável pela preparação inicial das bases de dados da Olist. Foram utilizados os arquivos de pedidos, itens, produtos, avaliações e clientes.

Nessa etapa, foram realizadas a leitura e a análise das bases, a verificação de valores ausentes e registros duplicados, a padronização dos nomes das colunas e a conversão das datas para o formato adequado.

Também foram feitos tratamentos de valores ausentes em algumas informações dos produtos e das avaliações, além da junção das cinco tabelas por meio de identificadores em comum.

Ao final, foi gerado o arquivo `Dataframe_Unido.csv`, reunindo os dados tratados para utilização nas próximas etapas do projeto.

**Arquivos:**

- `LimpaTrabalhoFinalRevisado.ipynb` — notebook com as etapas de limpeza, tratamento e junção dos dados.
- `Dataframe_Unido.csv` — base unificada gerada pela Frente 1.
- `limpeza_pipeline.py` — funções de limpeza utilizadas na integração com a Frente 3.

### 🔄 Frente 2 — Transformações e Feature Engineering

A Frente 2 ficou responsável por transformar os dados recebidos da Frente 1 e preparar uma tabela com informações úteis para a análise da experiência dos clientes.

Inicialmente, os dados foram organizados por pedido, evitando a contagem repetida de produtos, preços e fretes. Também foram consideradas as avaliações válidas de 1 a 5, mantendo a mais recente quando havia mais de uma avaliação para o mesmo pedido.

Em seguida, foram criados novos atributos relacionados ao tempo de entrega, atrasos, valores dos pedidos, proporção do frete e comentários dos clientes. As avaliações também foram classificadas em grupos para facilitar as comparações.

Foram aplicadas técnicas de codificação de variáveis categóricas (*One-Hot Encoding*), normalização MinMax e padronização Z-score. Por último, foi realizada uma análise de correlação e variância para apoiar a seleção dos atributos utilizados no estudo.

O resultado foi uma tabela analítica organizada por pedido, com **97.917 registros avaliados e 36 colunas**, além de um arquivo com os resultados da seleção de atributos.

**Arquivos:**

- `Frente2_Olist_Experiencia_Cliente.ipynb` — notebook com as transformações e a criação dos atributos.
- `tabela_analitica_frente2.csv` — tabela analítica gerada pela Frente 2.
- `selecao_atributos_frente2.csv` — resultados da correlação e variância dos atributos.
- `dicionario_colunas_frente2.csv` — descrição das colunas e dos tratamentos realizados.
- `transformacoes_pipeline.py` — funções de transformação utilizadas na integração com a Frente 3.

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

---

### 📈 Frente 4 — Visualização dos dados

A Frente 4 será responsável pela construção de uma aplicação interativa utilizando Streamlit, com o objetivo de apresentar os resultados da análise exploratória de maneira clara e acessível.

A aplicação deve permitir a visualização de indicadores e gráficos relacionados às avaliações dos consumidores, aos prazos de entrega e às características dos pedidos, além de oferecer filtros para explorar os dados.


---

## 🔗 Fluxo dos dados

| Etapa | Entrada | Resultado |
|---|---|---|
| **Frente 1** | Cinco bases originais da Olist | `Dataframe_Unido.csv` |
| **Frente 2** | Base unificada da Frente 1 | Tabela analítica e seleção de atributos |
| **Frente 3** | Cinco bases originais | Pipeline reproduzível e tabela analítica final |
| **Frente 4** | Tabela analítica final | Painel interativo em Streamlit |

As Frentes 1 e 2 também disponibilizam funções auxiliares utilizadas pela Frente 3, permitindo reproduzir o processamento a partir dos arquivos originais.

---

## 📁 Organização do repositório

| Pasta ou arquivo | Conteúdo |
|---|---|
| `Frente1/` | Notebook de limpeza, base unificada e funções auxiliares |
| `Frente2/` | Notebook de transformação, tabela analítica, seleção de atributos e dicionário de colunas |
| `Frente 3/` | Notebook do pipeline e tabela analítica final |
| `Frente4/` | Aplicação Streamlit (a ser publicada) |
| `base_de_dados_originais/` | Cinco arquivos CSV originais da Olist |
| `dicionario_de_dados.pdf` | Dicionário de dados da tabela analítica |
| `relatorio_final.pdf` | Relatório final do projeto (a ser produzido) |
| `uso_de_ia.md` | Registro da utilização de ferramentas de IA |
| `README.md` | Documentação geral do projeto |


---

## 🗂️ Bases de dados utilizadas

O projeto utiliza o conjunto **Brazilian E-Commerce Public Dataset by Olist**, disponibilizado publicamente no Kaggle.

Foram utilizadas cinco tabelas:

| Arquivo | Informações |
|---|---|
| `olist_orders_dataset.csv` | Pedidos e datas das entregas |
| `olist_order_items_dataset.csv` | Produtos, preços e fretes dos pedidos |
| `olist_products_dataset.csv` | Características dos produtos |
| `olist_order_reviews_dataset.csv` | Notas e comentários dos consumidores |
| `olist_customers_dataset.csv` | Informações dos clientes |

**Fonte:** [Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/data)

---

## 🧰 Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| **Python** | Desenvolvimento do processamento dos dados |
| **Pandas** | Leitura, limpeza, junção, agrupamento e transformação das tabelas |
| **NumPy** | Operações numéricas e criação de indicadores |
| **Jupyter Notebook** | Organização e execução das etapas do projeto |
| **Git e GitHub** | Versionamento e armazenamento dos arquivos |
| **Streamlit** | Desenvolvimento do painel interativo da Frente 4 |

---


## 📚 Documentação

Os notebooks, códigos, bases e arquivos gerados estão organizados nas respectivas pastas de cada frente.

O projeto também disponibiliza o documento [`dicionario_de_dados.pdf`](dicionario_de_dados.pdf), que apresenta as colunas da tabela analítica, seus tipos, origens, descrições e tratamentos aplicados.

O **relatório final** está disponível no arquivo `relatorio_final.pdf`, reunindo os procedimentos realizados, os resultados da análise exploratória e as conclusões do projeto.

---

**Projeto acadêmico — Ciência de Dados**

*Análise Exploratória de Dados da Olist | Gerência de Experiência do Cliente*
