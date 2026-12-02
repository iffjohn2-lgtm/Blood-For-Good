import streamlit as st


def mostrar_footer():

    st.markdown(
        """
<div class="footer">
<div class="footer-titulo">🩸 Blood For Good</div>
<div class="footer-subtitulo">
Conectando vidas. Compartilhando esperança.
</div>
<div class="footer-links">
<a href="https://www.gov.br/saude/pt-br" target="_blank">Ministério da Saúde</a>
<span>|</span>
<a href="https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/d/doacao-de-sangue" target="_blank">Doação de sangue</a>
</div>
<div class="footer-direitos">
© 2026 Blood For Good — Todos os direitos reservados.
</div>
</div>
""",
        unsafe_allow_html=True
    )