import streamlit as st
from services.triagem import avaliar_triagem


PORTARIA_URL = (
    "https://bvsms.saude.gov.br/bvs/saudelegis/gm/"
    "2026/prt11685_03_07_2026.html"
)


PERGUNTAS = [
    (
        "Qual é a sua faixa etária?",
        ["Menos de 16 anos", "16 a 17 anos", "18 a 59 anos",
         "60 a 69 anos", "70 anos ou mais"]
    ),
    (
        "Você pesa 50 kg ou mais?",
        ["Sim", "Não", "Não sei"]
    ),
    (
        "Você está se sentindo bem de saúde atualmente?",
        ["Sim", "Não", "Não sei"]
    ),
    (
        "Você possui alguma doença crônica, como hipertensão ou diabetes?",
        ["Sim", "Não", "Não sei"]
    ),
    (
        "Você possui ou já teve alguma infecção transmissível pelo sangue?",
        ["Sim", "Não", "Não sei", "Prefiro não responder"]
    ),
    (
        "Você faz uso contínuo de algum medicamento?",
        ["Sim", "Não"]
    ),
    (
        "Você fez alguma tatuagem ou colocou piercing recentemente?",
        ["Sim", "Não"]
    ),
    (
        "Você realizou alguma cirurgia recentemente?",
        ["Sim", "Não"]
    ),
    (
        "Você está grávida, amamentando ou passou por um parto recentemente?",
        ["Sim", "Não", "Não se aplica", "Prefiro não responder"]
    ),
    (
        "Quando foi sua última doação de sangue?",
        ["Nunca doei", "Há menos de 2 meses",
         "Entre 2 e 3 meses", "Há mais de 3 meses",
         "Não me lembro"]
    )
]


EXPLICACOES = [
    (
        "A idade é considerada para proteger a saúde do doador, "
        "pois determinadas faixas etárias exigem cuidados específicos."
    ),
    (
        "O peso corporal ajuda a determinar se o volume de sangue "
        "coletado é seguro para o organismo do doador."
    ),
    (
        "Avaliar as condições de saúde ajuda a evitar complicações "
        "durante e após a doação de sangue."
    ),
    (
        "Algumas doenças crônicas exigem avaliação individual. "
        "Ter uma doença crônica não significa necessariamente "
        "que você não possa doar."
    ),
    (
        "O histórico de infecções é avaliado para proteger "
        "a saúde do receptor e garantir maior segurança transfusional."
    ),
    (
        "O uso de medicamentos deve ser avaliado de acordo "
        "com a substância utilizada e a condição de saúde do doador. "
        "Não interrompa medicamentos por conta própria para doar sangue."
    ),
    (
        "Tatuagens e piercings podem exigir um período de espera "
        "devido ao risco de exposição a agentes infecciosos."
    ),
    (
        "Cirurgias recentes exigem avaliação da recuperação "
        "do organismo e das condições clínicas do candidato."
    ),
    (
        "Durante a gestação, a amamentação e após o parto, "
        "o organismo necessita de cuidados específicos."
    ),
    (
        "O intervalo entre doações permite que o organismo "
        "se recupere e reponha os componentes sanguíneos."
    )
]


def mostrar_gota(progresso, anterior):

    nivel = 220 - (progresso * 2.2)
    nivel_anterior = 220 - (anterior * 2.2)

    classe = "gota completa" if progresso == 100 else "gota"

    html = f"""
<div class="gota-container">
<svg class="{classe}" viewBox="0 0 200 220">
<defs>
<clipPath id="formato-gota">
<path d="M100 12 C85 48 34 93 34 143 A66 66 0 0 0 166 143 C166 93 115 48 100 12Z"/>
</clipPath>
<linearGradient id="cor-sangue" x1="0%" y1="0%" x2="70%" y2="100%">
<stop offset="0%" stop-color="#ef5350"/>
<stop offset="100%" stop-color="#b71c1c"/>
</linearGradient>
</defs>
<path d="M100 12 C85 48 34 93 34 143 A66 66 0 0 0 166 143 C166 93 115 48 100 12Z" fill="#ffffff" stroke="#b71c1c" stroke-width="3"/>
<g clip-path="url(#formato-gota)">
<g class="liquido-gota" style="--nivel: {nivel}px; --nivel-anterior: {nivel_anterior}px;">
<path class="onda-gota" d="M-200 0 Q-175 -10 -150 0 T-100 0 T-50 0 T0 0 T50 0 T100 0 T150 0 T200 0 T250 0 T300 0 T350 0 T400 0 V250 H-200Z" fill="url(#cor-sangue)"/>
</g>
</g>
<path d="M63 103 Q48 125 49 145" stroke="#ffffff" stroke-opacity="0.6" stroke-width="5" stroke-linecap="round" fill="none"/>
</svg>
<div class="gota-porcentagem">{progresso}%</div>
<div class="gota-descricao">{progresso // 10} de 10 perguntas respondidas</div>
</div>
"""

    st.markdown(html, unsafe_allow_html=True)


def reiniciar_quiz():

    st.session_state.quiz_etapa = 0
    st.session_state.quiz_respostas = {}
    st.session_state.quiz_progresso_anterior = 0


def mostrar_quiz():

    if "quiz_etapa" not in st.session_state:
        reiniciar_quiz()

    if "quiz_progresso_anterior" not in st.session_state:
        st.session_state.quiz_progresso_anterior = 0

    etapa = st.session_state.quiz_etapa
    total = len(PERGUNTAS)

    respondidas = len(st.session_state.quiz_respostas)

    progresso = int(respondidas / total * 100)

    st.markdown(
        '<div class="titulo-quiz">Pré-triagem do doador</div>',
        unsafe_allow_html=True
    )

    mostrar_gota(
        progresso,
        st.session_state.quiz_progresso_anterior
    )

    st.session_state.quiz_progresso_anterior = progresso

    if etapa < total:

        pergunta, opcoes = PERGUNTAS[etapa]

        resposta = st.session_state.quiz_respostas.get(etapa)

        st.markdown(
            f"""
<div class="card-quiz">
<div class="numero-pergunta">
PERGUNTA {etapa + 1} DE {total}
</div>
<div class="pergunta-quiz">
{pergunta}
</div>
</div>
""",
            unsafe_allow_html=True
        )

        for indice, opcao in enumerate(opcoes):

            texto_botao = opcao

            if resposta == opcao:
                texto_botao = f"✓ {opcao}"

            if st.button(
                texto_botao,
                key=f"quiz_{etapa}_{indice}",
                use_container_width=True
            ):

                st.session_state.quiz_respostas[etapa] = opcao
                st.rerun()

        if resposta is not None:

            with st.container(border=True):

                st.markdown(
                    "### 📖 Por que fazemos essa pergunta?"
                )

                st.write(EXPLICACOES[etapa])

                st.caption(
                    "Referência normativa: Portaria GM/MS nº 11.685, "
                    "de 2 de julho de 2026 — Anexo IV-B da Portaria "
                    "de Consolidação GM/MS nº 5/2017, "
                    "Título II, Capítulo I, Seção III."
                )

                st.markdown(
                    f"[Consultar portaria oficial]({PORTARIA_URL})"
                )

            texto_avancar = (
                "Ver resultado"
                if etapa == total - 1
                else "Próxima pergunta →"
            )

            if st.button(
                texto_avancar,
                key=f"avancar_{etapa}",
                use_container_width=True
            ):

                st.session_state.quiz_etapa += 1
                st.rerun()

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "← Voltar",
                use_container_width=True
            ):

                if etapa > 0:
                    st.session_state.quiz_etapa -= 1

                else:
                    reiniciar_quiz()
                    st.session_state.pagina = "inicio"

                st.rerun()

        with col2:

            if st.button(
                "Sair do quiz",
                use_container_width=True
            ):

                reiniciar_quiz()
                st.session_state.pagina = "inicio"
                st.rerun()

    else:

        resultado, orientacoes = avaliar_triagem(
            st.session_state.quiz_respostas
        )

        st.markdown(
            """
<div class="card-quiz">
<div class="pergunta-quiz">
Questionário concluído!
</div>
<p>Confira o resultado da sua pré-triagem.</p>
</div>
""",
            unsafe_allow_html=True
        )

        if resultado == "sem_impedimentos":

            st.success(
                "Nenhum impedimento foi identificado "
                "nas respostas do questionário."
            )

        elif resultado == "avaliacao":

            st.warning(
                "Algumas respostas precisam de avaliação profissional."
            )

        else:

            st.error(
                "Foram identificados possíveis impedimentos à doação."
            )

        for orientacao in orientacoes:

            st.write(f"• {orientacao}")

        st.info(
            "A confirmação da aptidão para doar sangue "
            "será realizada pelo hemocentro."
        )

        if resultado == "sem_impedimentos":

            if st.button(
                "Continuar cadastro",
                use_container_width=True
            ):

                reiniciar_quiz()
                st.session_state.pagina = "cadastro"
                st.rerun()

        else:

            if st.button(
                "Consultar locais de doação",
                use_container_width=True
            ):

                reiniciar_quiz()
                st.session_state.pagina = "geolocalizacao"
                st.rerun()

        if st.button(
            "Refazer questionário",
            use_container_width=True
        ):

            reiniciar_quiz()
            st.rerun()

        if st.button(
            "Voltar ao início",
            use_container_width=True
        ):

            reiniciar_quiz()
            st.session_state.pagina = "inicio"
            st.rerun()

        st.divider()

        st.markdown("**Referência normativa**")

        st.caption(
            "Ministério da Saúde. Portaria GM/MS nº 11.685, "
            "de 2 de julho de 2026."
        )

        st.markdown(
            f"[Acessar portaria completa]({PORTARIA_URL})"
        )

    st.caption(
        "Este questionário não substitui a triagem profissional."
    )