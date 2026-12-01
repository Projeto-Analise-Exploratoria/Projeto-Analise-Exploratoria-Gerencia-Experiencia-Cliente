import matplotlib.pyplot as plt
import streamlit as st

from painel_utils import area_conclusao, mostrar_resumo_recorte, obter_dados_filtrados


st.title("Pergunta 3: Que ação priorizar para reduzir as avaliações negativas?")
st.write("Use o ranking para apoiar a discussão da equipe. O painel não recomenda nem preenche uma ação automaticamente.")

dados, dados_completos, descricao = obter_dados_filtrados()
mostrar_resumo_recorte(dados, dados_completos, descricao)

total_notas_baixas = int(dados["nota_baixa"].sum())
taxa_notas_baixas = dados["nota_baixa"].mean() * 100
st.metric("Avaliações negativas (notas 1–2) no recorte", f"{total_notas_baixas:,} ({taxa_notas_baixas:.1f}% dos pedidos)")

opcoes_dimensao = {
    "Categoria do produto (item de maior valor)": "categoria_exibicao",
    "Estado do cliente (UF)": "estado_exibicao",
    "Situação da entrega": "situacao_exibicao",
}
rotulo_dimensao = st.selectbox("Agrupar oportunidades por", list(opcoes_dimensao))
dimensao = opcoes_dimensao[rotulo_dimensao]

if not total_notas_baixas:
    st.info("Não há pedidos com nota 1 ou 2 no recorte atual.")
    area_conclusao("prioridades")
    st.stop()

quantidade_grupos = dados[dimensao].nunique()
limite_superior = min(20, quantidade_grupos)
quantidade_exibida = 1 if limite_superior == 1 else st.slider(
    "Quantidade de grupos no ranking", min_value=1, max_value=limite_superior, value=min(10, limite_superior)
)

ranking = (
    dados.groupby(dimensao, as_index=False)
    .agg(
        pedidos=("nota_baixa", "size"), notas_baixas=("nota_baixa", "sum"),
        taxa_nota_baixa_pct=("nota_baixa", lambda serie: serie.mean() * 100),
        dias_atraso_medio=("dias_atraso", "mean"), proporcao_frete_media=("proporcao_frete", "mean"),
    )
)
ranking["participacao_notas_baixas_pct"] = ranking["notas_baixas"].div(total_notas_baixas).mul(100)
ranking = ranking.sort_values(["notas_baixas", "taxa_nota_baixa_pct"], ascending=[False, False]).head(quantidade_exibida)
ranking = ranking.rename(columns={
    dimensao: rotulo_dimensao, "taxa_nota_baixa_pct": "Taxa de notas 1–2 (%)",
    "dias_atraso_medio": "Dias de atraso — média", "proporcao_frete_media": "Proporção de frete — média",
    "participacao_notas_baixas_pct": "Participação das notas 1–2 (%)", "pedidos": "Pedidos", "notas_baixas": "Notas 1–2",
})

st.subheader("Ranking por volume de avaliações negativas")
st.dataframe(ranking.style.format({
    "Taxa de notas 1–2 (%)": "{:.2f}", "Dias de atraso — média": "{:.2f}",
    "Proporção de frete — média": "{:.3f}", "Participação das notas 1–2 (%)": "{:.2f}",
}), width="stretch", hide_index=True)

ranking_grafico = ranking.sort_values("Notas 1–2")
figura, eixo = plt.subplots(figsize=(9, max(4, quantidade_exibida * 0.42)))
eixo.barh(ranking_grafico[rotulo_dimensao].astype(str), ranking_grafico["Notas 1–2"])
eixo.set_xlabel("Quantidade de pedidos com notas 1–2")
eixo.set_ylabel("")
eixo.set_title("Grupos com maior volume de avaliações negativas")
st.pyplot(figura, width="stretch")
plt.close(figura)

with st.expander("Como usar este ranking"):
    st.write("O ranking é ordenado primeiro pelo volume de notas 1–2 e, em seguida, pela taxa dessas notas. As médias de atraso e de proporção do frete oferecem contexto para a avaliação da equipe, mas não estabelecem causalidade nem substituem a decisão de negócio.")
area_conclusao("prioridades")
