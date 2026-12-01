import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

from painel_utils import area_conclusao, formatar_percentual, mostrar_resumo_recorte, obter_dados_filtrados


st.title("Pergunta 2: O atraso na entrega explica as notas baixas? Em que medida?")
st.write("Pedidos sem as duas datas necessárias são mostrados separadamente e não entram no grupo de não atrasados.")

dados, dados_completos, descricao = obter_dados_filtrados()
mostrar_resumo_recorte(dados, dados_completos, descricao)

dados_validos = dados.dropna(subset=["atrasou_entrega", "nota_avaliacao"]).copy()
dados_validos["condicao_atraso"] = np.where(dados_validos["atrasou_entrega"].eq(1), "Atrasou", "Não atrasou")
dados_sem_data = dados[dados["atrasou_entrega"].isna()].copy()
taxa_atrasados = dados_validos.loc[dados_validos["atrasou_entrega"].eq(1), "nota_baixa"].mean() * 100
taxa_pontuais = dados_validos.loc[dados_validos["atrasou_entrega"].eq(0), "nota_baixa"].mean() * 100
taxa_sem_data = dados_sem_data["nota_baixa"].mean() * 100

coluna_1, coluna_2, coluna_3, coluna_4 = st.columns(4)
coluna_1.metric("Nota baixa em pedidos atrasados", formatar_percentual(taxa_atrasados))
coluna_2.metric("Nota baixa em pedidos não atrasados", formatar_percentual(taxa_pontuais))
coluna_3.metric(
    "Diferença entre as taxas",
    f"{taxa_atrasados - taxa_pontuais:+.1f} p.p." if pd.notna(taxa_atrasados) and pd.notna(taxa_pontuais) else "N/D",
)
coluna_4.metric(
    "Pedidos sem datas de entrega",
    f"{len(dados_sem_data):,} ({formatar_percentual(taxa_sem_data)} nota baixa)" if len(dados_sem_data) else "0",
)

if dados_validos.empty:
    st.info("Não há pedidos com informação suficiente para comparar atraso e avaliação neste recorte.")
    area_conclusao("atrasos")
    st.stop()

st.subheader("Notas baixas por condição de atraso")
tabela_atraso = (
    dados_validos.groupby("condicao_atraso", as_index=False)
    .agg(
        pedidos=("nota_baixa", "size"), notas_baixas=("nota_baixa", "sum"),
        taxa_nota_baixa_pct=("nota_baixa", lambda serie: serie.mean() * 100),
        nota_media=("nota_avaliacao", "mean"),
    )
    .sort_values("condicao_atraso")
)
st.dataframe(tabela_atraso.style.format({"taxa_nota_baixa_pct": "{:.2f}", "nota_media": "{:.2f}"}), width="stretch", hide_index=True)

grafico_1, grafico_2 = st.columns(2)
with grafico_1:
    figura, eixo = plt.subplots(figsize=(6, 4))
    eixo.bar(tabela_atraso["condicao_atraso"], tabela_atraso["taxa_nota_baixa_pct"])
    eixo.set_ylim(0, 100)
    eixo.set_ylabel("Taxa de notas 1–2 (%)")
    eixo.set_xlabel("")
    eixo.set_title("Notas baixas: atrasados x não atrasados")
    st.pyplot(figura, width="stretch")
    plt.close(figura)
with grafico_2:
    st.subheader("Intensidade do atraso")
    dados_dias = dados_validos.dropna(subset=["dias_atraso"]).copy()
    dados_dias["faixa_dias_atraso"] = pd.cut(
        dados_dias["dias_atraso"], bins=[-0.1, 0, 3, 7, 15, np.inf],
        labels=["0 dias", "1–3", "4–7", "8–15", "> 15"],
    )
    tabela_faixa = (
        dados_dias.dropna(subset=["faixa_dias_atraso"])
        .groupby("faixa_dias_atraso", observed=False, as_index=False)
        .agg(pedidos=("nota_baixa", "size"), taxa_nota_baixa_pct=("nota_baixa", lambda serie: serie.mean() * 100))
    )
    if tabela_faixa.empty:
        st.info("Não há dias de atraso disponíveis no recorte.")
    else:
        figura, eixo = plt.subplots(figsize=(6, 4))
        eixo.bar(tabela_faixa["faixa_dias_atraso"].astype(str), tabela_faixa["taxa_nota_baixa_pct"])
        eixo.set_ylim(0, 100)
        eixo.set_ylabel("Taxa de notas 1–2 (%)")
        eixo.set_xlabel("Dias de atraso")
        eixo.set_title("Notas baixas por faixa de atraso")
        st.pyplot(figura, width="stretch")
        plt.close(figura)
        st.dataframe(tabela_faixa.style.format({"taxa_nota_baixa_pct": "{:.2f}"}), width="stretch", hide_index=True)

with st.expander("Nota metodológica"):
    st.write("Atraso é analisado apenas quando há data de entrega ao cliente e data estimada. O atraso é a parte positiva da diferença entre essas datas; pedidos sem uma delas ficam fora da comparação principal e são exibidos no indicador separado.")
area_conclusao("atrasos")
