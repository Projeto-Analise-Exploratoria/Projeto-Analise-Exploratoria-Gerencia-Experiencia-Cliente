

# 📊 Análise Exploratória de Dados — Olist

### 🛒 Gerência de Experiência do Cliente

**Curso:** Bacharelado em Engenharia de Software  
**Instituição:** Centro Universitário Santo Agostinho (UNIFSA)  
**Disciplina:** Ciência de Dados  
**Professora:** Heloisa Guimarães  
**Período letivo:** 2026.2

Este projeto utiliza a base de dados da Olist para investigar fatores relacionados às avaliações dos consumidores, buscando compreender os motivos associados à insatisfação e identificar oportunidades de melhoria na experiência de compra.

---

## 👥 Integrantes e divisão das frentes

| Integrante | Frente | Responsabilidade |
|---|---|---|
| Alisson Araújo | Frente 1 | Limpeza e tratamento dos dados |
| Ronald Guimarães | Frente 2 | Transformações e Feature Engineering |
| Giovane Ferreira | Frente 3 | Pipeline de pré-processamento e reprodutibilidade |
| Artur Oliveira | Frente 4 | Painel em Streamlit e visualização dos resultados |

---

## 🎯 Briefing recebido

### Briefing 2 — Gerência de Experiência do Cliente

O desafio apresentado à equipe foi investigar os fatores relacionados às avaliações negativas dos consumidores da Olist.

O cliente relatou preocupação com a média das avaliações e com a dificuldade de identificar os motivos de insatisfação, principalmente nos casos em que o consumidor atribui uma nota baixa, mas não deixa comentários.

A proposta do trabalho é analisar os dados disponíveis para compreender melhor esses problemas e apresentar informações que possam ajudar a empresa a definir prioridades para melhorar a experiência dos clientes.

### ❓ Perguntas de negócio

1. **O que diferencia os pedidos avaliados com nota 1 ou 2 dos pedidos avaliados com nota 5?**

2. **O atraso na entrega explica as notas baixas? Em que medida?**

3. **Que ação a empresa deveria priorizar para reduzir as avaliações negativas?**

Essas três perguntas orientaram as etapas de tratamento, transformação e análise exploratória dos dados.

---

## 🔗 Links do projeto

**Painel publicado no Streamlit:**

[Painel Interativo — Experiência do Cliente Olist](https://olist-experiencia-cliente-2026.streamlit.app/)

**Repositório no GitHub:**

[Projeto — Análise Exploratória de Dados da Olist](https://github.com/Projeto-Analise-Exploratoria/Projeto-Analise-Exploratoria-Gerencia-Experiencia-Cliente)

**Base de dados utilizada:**

[Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/data)

---

## 🛠️ Processo de tratamento dos dados

O desenvolvimento foi dividido em quatro frentes, contemplando a preparação inicial das bases, as transformações necessárias para a análise, a integração do processamento e a visualização dos resultados.

### 🧹 Frente 1 — Limpeza e tratamento dos dados

A Frente 1 ficou responsável pela preparação inicial das bases de dados da Olist. Foram utilizados os arquivos de pedidos, itens, produtos, avaliações e clientes.

Nessa etapa, foram realizadas a leitura e a análise das bases, a verificação de valores ausentes e registros duplicados, a padronização dos nomes das colunas e a conversão das datas para o formato adequado.

Também foram feitos tratamentos de valores ausentes em algumas informações dos produtos e das avaliações, além da junção das cinco tabelas por meio de identificadores em comum.

Ao final, foi gerado o arquivo `Dataframe_Unido.csv`, reunindo os dados tratados para utilização nas próximas etapas do projeto.

**Arquivos:**

- `Frente1/LimpaTrabalhoFinalRevisado.ipynb` — notebook com as etapas de limpeza, tratamento e junção dos dados.
- `Frente1/Dataframe_Unido.csv` — base unificada gerada pela Frente 1.
- `Frente1/limpeza_pipeline.py` — funções de limpeza utilizadas na integração com a Frente 3.

### 🔄 Frente 2 — Transformações e Feature Engineering

A Frente 2 ficou responsável por transformar os dados recebidos da Frente 1 e preparar uma tabela com informações úteis para a análise da experiência dos clientes.

Inicialmente, os dados foram organizados por pedido, evitando a contagem repetida de produtos, preços e fretes. Também foram consideradas as avaliações válidas de 1 a 5, mantendo a mais recente quando havia mais de uma avaliação para o mesmo pedido.

Em seguida, foram criados novos atributos relacionados ao tempo de entrega, atrasos, valores dos pedidos, proporção do frete e comentários dos clientes. As avaliações também foram classificadas em grupos para facilitar as comparações.

Foram aplicadas técnicas de codificação de variáveis categóricas (*One-Hot Encoding*), normalização MinMax e padronização Z-score.

Por último, foi realizada uma análise de correlação e variância para apoiar a seleção dos atributos utilizados no estudo.

O resultado foi uma tabela analítica organizada por pedido, com **97.917 registros avaliados e 36 colunas**, além de um arquivo com os resultados da seleção de atributos.

**Arquivos:**

- `Frente2/Frente2_Olist_Experiencia_Cliente.ipynb` — notebook com as transformações e a criação dos atributos.
- `Frente2/tabela_analitica_frente2.csv` — tabela analítica gerada pela Frente 2.
- `Frente2/selecao_atributos_frente2.csv` — resultados da correlação e variância dos atributos.
- `Frente2/dicionario_colunas_frente2.csv` — descrição das colunas e dos tratamentos realizados.
- `Frente2/transformacoes_pipeline.py` — funções de transformação utilizadas na integração com a Frente 3.

### 🔗 Frente 3 — Pipeline de Pré-processamento e Reprodutibilidade

A Frente 3 ficou responsável pela integração dos tratamentos realizados nas Frentes 1 e 2, permitindo executar as etapas de limpeza, junção das tabelas, criação de atributos e transformações de forma automatizada.

A função principal `preprocessar()` recebe os cinco conjuntos de dados originais da Olist e retorna uma tabela analítica preparada para análise.

Também foram implementados testes de validação e reprodutibilidade, utilizando a base completa e uma amostra de 100 pedidos, para verificar a consistência dos resultados e a ausência de pedidos duplicados.

Na execução registrada no notebook, o pipeline gerou uma tabela com **97.917 pedidos e 36 colunas**. O teste com uma amostra de 100 pedidos também foi executado, produzindo 98 registros avaliados e mantendo a estrutura de 36 colunas.

O CSV final gerado possui aproximadamente 33 MB, ficando abaixo do limite de 100 MB exigido pela professora.

**Arquivos:**

- `Frente 3/pipeline.ipynb` — notebook com a função principal, os testes e a exportação.
- `Frente 3/tabela_analitica_final.csv` — tabela analítica final.

**Arquivos auxiliares utilizados:**

- `Frente1/limpeza_pipeline.py`
- `Frente2/transformacoes_pipeline.py`

### 📈 Frente 4 — Painel em Streamlit

A Frente 4, desenvolvida por Artur Oliveira, ficou responsável pela criação e publicação do painel interativo em Streamlit, utilizando a tabela analítica final produzida nas etapas anteriores.

O painel foi organizado em três páginas, correspondentes às perguntas do briefing.

**Página 1 — Comparação entre avaliações**

Apresenta diferenças entre pedidos avaliados com notas 1 e 2 e aqueles que receberam nota 5.

São exibidos indicadores relacionados ao tempo de entrega, valor dos pedidos, frete, quantidade de itens e comentários dos clientes, além de tabelas comparativas e gráficos.

**Página 2 — Impacto dos atrasos**

Analisa a relação entre os atrasos nas entregas e as avaliações negativas.

A página permite comparar a frequência de notas baixas entre pedidos atrasados e não atrasados, além de analisar diferentes faixas de atraso.

**Página 3 — Prioridades**

Apresenta indicadores e rankings que auxiliam na identificação de grupos com maior quantidade de avaliações negativas.

É possível comparar resultados por categoria de produto, estado do cliente e situação da entrega, considerando também informações sobre atraso e frete.

**Filtros interativos**

O painel disponibiliza filtros por:

- Período da compra.
- Estado do cliente (UF).
- Categoria do produto.
- Situação da entrega.

Esses filtros permitem analisar diferentes recortes dos dados e atualizar os indicadores apresentados.

A aplicação utiliza o arquivo `tabela_analitica_final.csv`, disponibilizado no repositório, e foi publicada no Streamlit Community Cloud.

**Arquivos:**

- `Frente4/app.py` — arquivo principal do painel.
- `Frente4/painel_utils.py` — funções auxiliares, carregamento de dados e filtros.
- `Frente4/paginas/01_comparativo_notas.py` — página de comparação das avaliações.
- `Frente4/paginas/02_atrasos.py` — página de análise dos atrasos.
- `Frente4/paginas/03_prioridades.py` — página de prioridades.
- `Frente4/requirements.txt` — dependências necessárias para executar a aplicação.
- `Frente4/tabela_analitica_final.csv` — dados utilizados pelo painel.

**Link da aplicação:**

https://olist-experiencia-cliente-2026.streamlit.app/

---

## ⚠️ Principais desafios encontrados

### 1. Integração das bases de dados

Foi necessário reunir as cinco tabelas da Olist, relacionando corretamente pedidos, produtos, avaliações e clientes.

### 2. Registros duplicados

As junções geraram repetições de alguns pedidos. Para evitar erros nos cálculos, utilizamos métodos de agrupamento e remoção de duplicações.

### 3. Valores ausentes e datas inconsistentes

Alguns campos apresentavam informações ausentes ou datas incoerentes, exigindo tratamentos para manter a qualidade dos dados.

### 4. Criação de novos atributos

Foi necessário calcular informações como tempo de entrega, atrasos e proporção do frete para responder às perguntas do briefing.

### 5. Integração do pipeline

Um dos desafios foi reunir os tratamentos das Frentes 1 e 2 em um processo automatizado, capaz de gerar a tabela analítica a partir dos arquivos originais.

### 6. Publicação do painel

Na etapa de publicação, foi necessário configurar a autorização de acesso do Streamlit à organização do GitHub. Após a liberação, o painel foi publicado no Streamlit Community Cloud.

---

## 📊 Resultados da análise exploratória

A tabela analítica gerada contém **97.917 pedidos avaliados e 36 colunas**, organizados de maneira que cada pedido apareça uma única vez.

Para investigar os fatores relacionados às avaliações dos consumidores, foram criados indicadores de atraso, duração das entregas, valores dos pedidos e características dos comentários.

Também foi realizada uma análise de correlação entre os atributos numéricos e as notas de avaliação.

### Comparação entre os grupos de avaliação

| Grupo | Quantidade de pedidos | Tempo médio de entrega | Taxa de atraso |
|---|---:|---:|---:|
| Notas 1 e 2 | 13.894 | 20,2 dias | 32,4% |
| Notas 3 e 4 | 27.092 | 12,9 dias | 5,0% |
| Nota 5 | 56.931 | 10,7 dias | 1,9% |

Os pedidos com notas baixas apresentaram tempos de entrega maiores e uma frequência mais elevada de atrasos.

Entre os pedidos avaliados com notas 1 e 2, aproximadamente 32,4% dos pedidos com informação válida de atraso chegaram depois do prazo estimado. Entre os pedidos avaliados com nota 5, esse percentual foi de 1,9%.

As médias de entrega e as taxas de atraso foram calculadas considerando os registros com informações válidas para cada indicador.

### Correlações observadas

| Atributo | Correlação com a nota |
|---|---:|
| Entrega antes do prazo | +0,428 |
| Indicador de atraso na entrega | -0,392 |
| Tamanho do comentário | -0,384 |
| Entrega atrasada | -0,364 |
| Tempo total de entrega | -0,334 |
| Tempo de transporte | -0,301 |
| Valor do frete | -0,088 |
| Valor dos produtos | -0,039 |

Os valores foram obtidos do arquivo `selecao_atributos_frente2.csv`.

A correlação de Pearson foi utilizada para verificar a direção e a intensidade da relação linear entre diferentes atributos e as notas dos clientes.

As correlações positivas indicam que valores maiores de determinado atributo tendem a estar associados a avaliações mais altas. Já as negativas indicam uma tendência de associação com avaliações menores.

Esses resultados ajudam a identificar padrões, mas não comprovam, isoladamente, uma relação de causa e efeito.

---

## 💡 Principais conclusões

### 1. Diferenças entre avaliações negativas e positivas

Os fatores relacionados à entrega apresentaram maior associação com as notas dos clientes do que os valores dos produtos e do frete.

Os pedidos com notas 1 e 2 demoraram, em média, 20,2 dias para chegar, enquanto os pedidos avaliados com nota 5 demoraram 10,7 dias.

Entregas antecipadas apresentaram correlação positiva com as avaliações (+0,428), enquanto o tempo de entrega apresentou correlação negativa (-0,334).

### 2. Relação entre atrasos e avaliações negativas

O atraso na entrega apresentou correlação negativa de -0,392 com as notas, indicando que pedidos atrasados tendem a receber avaliações menores.

A análise descritiva também mostrou uma frequência de atrasos maior entre os pedidos avaliados com notas 1 e 2.

Apesar disso, outros fatores também podem influenciar a satisfação dos consumidores. Os resultados mostram associações, não uma comprovação de causalidade.

### 3. Ação prioritária para reduzir avaliações negativas

Os resultados apontam que reduzir os atrasos nas entregas é uma prioridade a ser considerada pela empresa.

Melhorar o acompanhamento dos prazos e a comunicação com os clientes pode contribuir para uma experiência de compra mais satisfatória.

O painel interativo também permite investigar categorias, estados e situações de entrega que concentram mais avaliações negativas, auxiliando na definição de prioridades de atuação.

---

## 📁 Organização do repositório

| Pasta ou arquivo | Conteúdo |
|---|---|
| `Frente1/` | Notebook de limpeza, base unificada e funções auxiliares |
| `Frente2/` | Notebook de transformação, tabela analítica, seleção de atributos e dicionário de colunas |
| `Frente 3/` | Pipeline de pré-processamento e tabela analítica final |
| `Frente4/` | Aplicação em Streamlit, páginas, dependências e tabela analítica |
| `base_de_dados_originais/` | Cinco arquivos CSV originais da Olist |
| `dicionario_de_dados.pdf` | Dicionário de dados da tabela analítica |
| `uso_de_ia.md` | Registro da utilização de ferramentas de Inteligência Artificial |
| `README.md` | Documentação geral do projeto |

O relatório final em PDF será acrescentado à documentação do repositório.

---

## 🗂️ Bases de dados utilizadas

O projeto utiliza o conjunto **Brazilian E-Commerce Public Dataset by Olist**, disponibilizado publicamente no Kaggle.

Foram utilizadas cinco tabelas:

| Arquivo | Informações |
|---|---|
| `olist_orders_dataset.csv` | Pedidos e datas das entregas |
| `olist_order_items_dataset.csv` | Itens, preços e valores de frete |
| `olist_products_dataset.csv` | Características dos produtos |
| `olist_order_reviews_dataset.csv` | Notas e comentários dos consumidores |
| `olist_customers_dataset.csv` | Informações dos clientes |

**Fonte:** [Brazilian E-Commerce Public Dataset by Olist — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/data)

---

## 🧰 Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| **Python** | Desenvolvimento das etapas de processamento |
| **Pandas** | Leitura, limpeza, agrupamento, junção e transformação dos dados |
| **NumPy** | Operações numéricas e criação de indicadores |
| **Jupyter Notebook** | Organização e execução dos códigos |
| **Matplotlib** | Construção dos gráficos do painel |
| **Git e GitHub** | Versionamento e compartilhamento dos arquivos |
| **Streamlit** | Desenvolvimento do painel interativo |
| **Streamlit Community Cloud** | Publicação da aplicação |

---

## 📚 Documentação

Os notebooks, códigos e arquivos gerados estão organizados nas pastas de cada frente.

O documento [`dicionario_de_dados.pdf`](dicionario_de_dados.pdf) apresenta as colunas da tabela analítica, seus tipos, origens, descrições e tratamentos aplicados.

O arquivo [`uso_de_ia.md`](uso_de_ia.md) registra a utilização de ferramentas de Inteligência Artificial durante o desenvolvimento do projeto.

A aplicação pode ser acessada publicamente pelo link:

**[Acessar o painel da Olist no Streamlit](https://olist-experiencia-cliente-2026.streamlit.app/)**

O relatório final em PDF será disponibilizado no repositório após sua finalização.

---

**Projeto acadêmico — Ciência de Dados**

*Análise Exploratória de Dados da Olist | Gerência de Experiência do Cliente*
