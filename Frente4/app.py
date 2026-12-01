import streamlit as st

# [IA] registro 8 - Estrutura multipágina revisada com apoio de IA; validação final pela equipe.
st.set_page_config(
    page_title="Experiência do Cliente — Olist",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

pagina = st.navigation(
    [
        st.Page(
            "paginas/01_comparativo_notas.py",
            title="Notas 1–2 x Nota 5",
            icon="⭐",
        ),
        st.Page(
            "paginas/02_atrasos.py",
            title="Impacto dos atrasos",
            icon="🚚",
        ),
        st.Page(
            "paginas/03_prioridades.py",
            title="Prioridades",
            icon="🎯",
        ),
    ],
    position="sidebar",
)

pagina.run()
