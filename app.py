
import streamlit as st
from pages.geolocalizacao import exibir_geolocalizacao
from pathlib import Path
from pages.inicio import mostrar_inicio
from pages.cadastroDoador import mostrar_cadastro_doador
from pages.quiz import mostrar_quiz
from views.footer import mostrar_footer


st.set_page_config(
    page_title="Blood For Good",
    page_icon="gota.png",
    layout="centered"
)


def carregar_css():
    caminho = Path(__file__).parent / "style" / "app.css"

    with open(caminho, "r", encoding="utf-8") as arquivo:
        st.markdown(
            f"<style>{arquivo.read()}</style>",
            unsafe_allow_html=True
        )


carregar_css()


if "pagina" not in st.session_state:
    st.session_state.pagina = "inicio"


if st.session_state.pagina == "inicio":
    mostrar_inicio()

elif st.session_state.pagina == "cadastro":
    mostrar_cadastro_doador()

elif st.session_state.pagina == "geolocalizacao":
    exibir_geolocalizacao()

elif st.session_state.pagina == "quiz":
    mostrar_quiz()


mostrar_footer()
