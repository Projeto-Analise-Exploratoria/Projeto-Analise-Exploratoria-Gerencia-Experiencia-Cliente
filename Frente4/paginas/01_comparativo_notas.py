import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from painel_utils import area_conclusao, formatar_percentual, mostrar_resumo_recorte, obter_dados_filtrados


st.title("Pergunta 1: O que diferencia pedidos com notas 1–2 dos de nota 5?")
st.write("Compare os indicadores do recorte selecionado, sem interpretar os resultados automaticamente.")

dados, dados_completos, descricao = obter_dados_filtrados()
mostrar_resumo_recorte(dados, dados_completos, descricao)

comparacao = dados[dados["nota_avaliacao"].isin([1, 2, 5])].copy()
comparacao["grupo_comparacao"] = np.where(
    comparacao["nota_avaliacao"].isin([1, 2]), "Notas 1–2", "Nota 5"
)
if comparacao.empty:
    st.info("O recorte atual não contém pedidos com notas 1, 2 ou 5.")
    st.stop()

baixas = comparacao[comparacao["grupo_comparacao"] == "Notas 1–2"]
altas = comparacao[comparacao["grupo_comparacao"] == "Nota 5"]
coluna_1, coluna_2, coluna_3, coluna_4 = st.columns(4)
coluna_1.metric("Pedidos com notas 1–2", f"{len(baixas):,}")
coluna_2.metric("Pedidos com nota 5", f"{len(altas):,}")
coluna_3.metric("Com comentário — notas 1–2", formatar_percentual(baixas["tem_comentario"].mean() * 100))
coluna_4.metric("Com comentário — nota 5", formatar_percentual(altas["tem_comentario"].mean() * 100))

st.subheader("Indicadores comparativos")
indicadores = {
    "Valor dos produtos (R$)": "valor_produtos", "Frete (R$)": "valor_frete",
    "Valor total do pedido (R$)": "valor_total_pedido", "Proporção do frete": "proporcao_frete",
    "Quantidade de itens": "qtd_itens", "Tempo de entrega (dias)": "tempo_entrega_dias",
    "Tempo até a transportadora (dias)": "tempo_ate_transportadora_dias",
    "Tempo em transporte (dias)": "tempo_transporte_dias", "Desvio do prazo (dias)": "desvio_prazo_dias",
    "Dias de atraso": "dias_atraso", "Tamanho do comentário": "tamanho_comentario",
}
linhas = []
for rotulo, coluna in indicadores.items():
    serie_baixa = baixas[coluna].dropna()
    serie_alta = altas[coluna].dropna()
    linhas.append({
        "Indicador": rotulo, "Média — notas 1–2": serie_baixa.mean(),
        "Mediana — notas 1–2": serie_baixa.median(), "Média — nota 5": serie_alta.mean(),
        "Mediana — nota 5": serie_alta.median(), "Pedidos válidos — notas 1–2": len(serie_baixa),
        "Pedidos válidos — nota 5": len(serie_alta),
    })
resumo = pd.DataFrame(linhas)
st.dataframe(resumo.style.format({
    "Média — notas 1–2": "{:.2f}", "Mediana — notas 1–2": "{:.2f}",
    "Média — nota 5": "{:.2f}", "Mediana — nota 5": "{:.2f}",
}), width="stretch", hide_index=True)

grafico_1, grafico_2 = st.columns(2)
with grafico_1:
    st.subheader("Situação da entrega")
    tabela_situacao = pd.crosstab(comparacao["grupo_comparacao"], comparacao["situacao_exibicao"], normalize="index").mul(100)
    figura, eixo = plt.subplots(figsize=(7, 4))
    tabela_situacao.plot(kind="bar", stacked=True, ax=eixo)
    eixo.set_ylabel("Pedidos (%)")
    eixo.set_xlabel("")
    eixo.tick_params(axis="x", rotation=0)
    eixo.legend(title="Situação", bbox_to_anchor=(1.02, 1), loc="upper left")
    st.pyplot(figura, width="stretch")
    plt.close(figura)
with grafico_2:
    st.subheader("Distribuição do tempo de entrega")
    dados_tempo = comparacao.dropna(subset=["tempo_entrega_dias"])
    if dados_tempo.empty:
        st.info("Não há dados de tempo de entrega no recorte.")
    else:
        figura, eixo = plt.subplots(figsize=(7, 4))
        dados_tempo.boxplot(column="tempo_entrega_dias", by="grupo_comparacao", showfliers=False, ax=eixo)
        figura.suptitle("")
        eixo.set_title("Tempo de entrega sem outliers extremos")
        eixo.set_ylabel("Dias")
        eixo.set_xlabel("")
        st.pyplot(figura, width="stretch")
        plt.close(figura)

with st.expander("Nota metodológica"):
    st.write("A tabela apresenta médias e medianas somente para pedidos com valor disponível em cada indicador. O gráfico de tempo oculta outliers apenas na visualização; os valores permanecem na tabela.")
area_conclusao("comparativo_notas")
