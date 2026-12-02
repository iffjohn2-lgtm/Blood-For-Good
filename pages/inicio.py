import streamlit as st
from pathlib import Path


def mostrar_inicio():

    caminho_logo = Path(__file__).resolve().parent.parent / "assets" / "imagens" / "gota.png"

    col_logo1, col_logo2, col_logo3 = st.columns(3)

    with col_logo2:
        if caminho_logo.is_file():
            st.image(str(caminho_logo), width=150)

    st.markdown(
        '<div class="titulo"> Blood For Good</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitulo">Conectando vidas. Compartilhando esperança.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="card" style="text-align: center;">
            <span style="color: #555555 !important;">
                Uma plataforma para conectar doadores de sangue
                a pessoas que precisam de doação.
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🩸 Quero doar", use_container_width=True):
            st.session_state.pagina = "cadastro"
            st.rerun()

        if st.button("📍 Locais de doação", use_container_width=True):
            st.session_state.pagina = "geolocalizacao"
            st.rerun()

    with col2:
        if st.button("🏥 Preciso de sangue", use_container_width=True):
            st.info(
                "A área de solicitação de sangue será desenvolvida posteriormente."
            )

        if st.button("📋 Quiz de pré-triagem", use_container_width=True):
            st.session_state.pagina = "quiz"
            st.rerun()

    st.markdown("---")

    st.markdown(
        """
        <div class="card">
            <h3 style="text-align: center;">
                ❤️ Uma doação pode salvar vidas
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

