from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


# [IA] registro 8 - Funções de validação e filtros revisadas com apoio de IA; validação final pela equipe.
COLUNAS_OBRIGATORIAS = {
    "id_pedido",
    "nota_avaliacao",
    "mes_compra",
    "estado_cliente",
    "categoria_produto",
    "situacao_entrega",
    "valor_produtos",
    "valor_frete",
    "valor_total_pedido",
    "proporcao_frete",
    "qtd_itens",
    "tempo_entrega_dias",
    "tempo_ate_transportadora_dias",
    "tempo_transporte_dias",
    "desvio_prazo_dias",
    "dias_atraso",
    "atrasou_entrega",
    "tem_comentario",
    "tamanho_comentario",
}

COLUNAS_NUMERICAS = [
    "nota_avaliacao", "valor_produtos", "valor_frete", "valor_total_pedido",
    "proporcao_frete", "qtd_itens", "tempo_entrega_dias",
    "tempo_ate_transportadora_dias", "tempo_transporte_dias", "desvio_prazo_dias",
    "dias_atraso", "atrasou_entrega", "tem_comentario", "tamanho_comentario",
]

COLUNAS_DATA = [
    "marca_temporal_compra_pedido",
    "data_entrega_pedido_cliente",
    "data_estimada_entrega_pedido",
]


@st.cache_data(show_spinner="Carregando a tabela analítica...")
def carregar_dados() -> pd.DataFrame:
    diretorio = Path(__file__).resolve().parent
    candidatos = [
        diretorio / "tabela_analitica_final.csv",
        diretorio.parent / "Frente 3" / "tabela_analitica_final.csv",
        diretorio.parent / "Frente3" / "tabela_analitica_final.csv",
    ]
    caminho_csv = next((caminho for caminho in candidatos if caminho.exists()), None)
    if caminho_csv is None:
        raise FileNotFoundError(
            "Não foi possível localizar 'tabela_analitica_final.csv' em Frente4 nem em Frente 3."
        )

    dados = pd.read_csv(caminho_csv, low_memory=False)
    colunas_ausentes = sorted(COLUNAS_OBRIGATORIAS.difference(dados.columns))
    if colunas_ausentes:
        raise ValueError(
            "A tabela analítica não contém as colunas necessárias: "
            + ", ".join(colunas_ausentes)
        )

    for coluna in COLUNAS_NUMERICAS:
        dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")
    for coluna in COLUNAS_DATA:
        if coluna in dados.columns:
            dados[coluna] = pd.to_datetime(dados[coluna], errors="coerce")

    mes_original = pd.to_datetime(dados["mes_compra"], format="%Y-%m", errors="coerce")
    mes_compra = mes_original.fillna(dados["marca_temporal_compra_pedido"])
    dados["mes_compra"] = mes_compra.dt.strftime("%Y-%m").fillna("Sem data de compra")
    dados["categoria_exibicao"] = dados["categoria_produto"].fillna("Sem categoria")
    dados["estado_exibicao"] = dados["estado_cliente"].fillna("Sem estado")
    dados["situacao_exibicao"] = dados["situacao_entrega"].fillna("sem_data")
    dados["nota_baixa"] = dados["nota_avaliacao"].isin([1, 2]).astype("int8")

    possui_datas_entrega = (
        dados["data_entrega_pedido_cliente"].notna()
        & dados["data_estimada_entrega_pedido"].notna()
    )
    atraso_calculado = (
        dados["data_entrega_pedido_cliente"]
        - dados["data_estimada_entrega_pedido"]
    ).dt.total_seconds() / 86_400
    atraso_calculado = atraso_calculado.clip(lower=0)
    mascara_dias_ausentes = possui_datas_entrega & dados["dias_atraso"].isna()
    dados.loc[mascara_dias_ausentes, "dias_atraso"] = atraso_calculado[mascara_dias_ausentes]
    mascara_atraso_ausente = possui_datas_entrega & dados["atrasou_entrega"].isna()
    dados.loc[mascara_atraso_ausente, "atrasou_entrega"] = (
        dados.loc[mascara_atraso_ausente, "dias_atraso"].gt(0).astype("int8")
    )
    dados.loc[~possui_datas_entrega, ["dias_atraso", "atrasou_entrega"]] = np.nan

    return dados


def obter_dados_filtrados() -> tuple[pd.DataFrame, pd.DataFrame, str]:
    dados_completos = carregar_dados()
    st.sidebar.header("Filtros globais")
    st.sidebar.caption("Os filtros são aplicados à página aberta.")

    meses = sorted(
        mes for mes in dados_completos["mes_compra"].unique() if mes != "Sem data de compra"
    )
    if not meses:
        st.error("Não há meses válidos para aplicar o filtro de período.")
        st.stop()

    mes_inicial, mes_final = st.sidebar.select_slider(
        "Período da compra", options=meses, value=(meses[0], meses[-1])
    )
    estados = sorted(dados_completos["estado_exibicao"].unique())
    estados_selecionados = st.sidebar.multiselect("Estado do cliente (UF)", estados)
    categorias = sorted(dados_completos["categoria_exibicao"].unique())
    categorias_selecionadas = st.sidebar.multiselect(
        "Categoria do produto (item de maior valor)", categorias
    )
    situacoes = sorted(dados_completos["situacao_exibicao"].unique())
    situacoes_selecionadas = st.sidebar.multiselect("Situação da entrega", situacoes)
    incluir_sem_mes = False
    if (dados_completos["mes_compra"] == "Sem data de compra").any():
        incluir_sem_mes = st.sidebar.checkbox("Incluir pedidos sem data de compra")

    dados = dados_completos[
        dados_completos["mes_compra"].between(mes_inicial, mes_final)
    ].copy()
    if incluir_sem_mes:
        dados = pd.concat(
            [dados, dados_completos[dados_completos["mes_compra"] == "Sem data de compra"]]
        )
    if estados_selecionados:
        dados = dados[dados["estado_exibicao"].isin(estados_selecionados)]
    if categorias_selecionadas:
        dados = dados[dados["categoria_exibicao"].isin(categorias_selecionadas)]
    if situacoes_selecionadas:
        dados = dados[dados["situacao_exibicao"].isin(situacoes_selecionadas)]

    descricao = f"Período: {mes_inicial} a {mes_final}"
    if incluir_sem_mes:
        descricao += " + pedidos sem data de compra"
    return dados, dados_completos, descricao


def mostrar_resumo_recorte(
    dados: pd.DataFrame, dados_completos: pd.DataFrame, descricao: str
) -> None:
    st.caption(
        f"Pedidos no recorte: **{len(dados):,}** de **{len(dados_completos):,}** | {descricao}"
    )
    if dados.empty:
        st.warning("Nenhum pedido corresponde aos filtros selecionados. Ajuste os filtros na barra lateral.")
        st.stop()


def area_conclusao(chave: str) -> None:
    st.subheader("Conclusão da equipe")
    st.text_area(
        "Registre aqui a interpretação e a decisão da equipe.",
        key=f"conclusao_{chave}",
        placeholder="Espaço reservado para a conclusão da equipe.",
        help="Este texto permanece apenas durante a sessão do painel e não altera os dados.",
    )


def formatar_percentual(valor: float) -> str:
    return f"{valor:.1f}%" if pd.notna(valor) else "N/D"
