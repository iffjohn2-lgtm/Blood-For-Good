
import streamlit as st
import mysql.connector
from datetime import date
from database.conection import conectar


def mostrar_cadastro_doador():

    st.markdown(
        '<div class="titulo">🩸 Cadastro do Doador</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitulo">Preencha seus dados para começar seu cadastro.</div>',
        unsafe_allow_html=True
    )

    if st.button("← Voltar"):
        st.session_state.pagina = "inicio"
        st.rerun()

    st.markdown("## Dados pessoais")

    nome = st.text_input(
        "Nome completo",
        placeholder="Digite seu nome completo"
    )

    data_nascimento = st.date_input(
        "Data de nascimento",
        value=None,
        min_value=date(1900, 1, 1),
        max_value=date(2100, 12, 31),
        format="DD/MM/YYYY"
    )

    cpf = st.text_input(
        "CPF",
        placeholder="000.000.000-00"
    )

    email = st.text_input(
        "Email",
        placeholder="Digite o email"
    )

    ddd = st.text_input(
        "DDD",
        placeholder="Digite o DDD. Ex.: 21"
    )

    telefone = st.text_input(
        "Telefone",
        placeholder="00000-0000"
    )

    tipo_sanguineo = st.selectbox(
        "Tipo sanguíneo",
        [
            "Selecione",
            "A+",
            "A-",
            "B+",
            "B-",
            "AB+",
            "AB-",
            "O+",
            "O-"
        ]
    )

    with st.expander("Não sei meu tipo sanguíneo. Como descobrir?"):
        st.write(
            "Você pode descobrir seu tipo sanguíneo realizando "
            "um exame de tipagem sanguínea em um laboratório "
            "ou consultando registros de doações anteriores."
        )

        st.write(
            "Não é necessário saber seu tipo sanguíneo para doar sangue. "
            "O hemocentro realiza a tipagem sanguínea."
        )

        st.write(
            "Não selecione um tipo sanguíneo aleatoriamente."
        )

    cidade = st.selectbox(
        "Cidade",
        [
            "Selecione sua cidade",
            "Aperibé",
            "Bom Jesus do Itabapoana",
            "Cambuci",
            "Campos dos Goytacazes",
            "Cardoso Moreira",
            "Carapebus",
            "Conceição de Macabu",
            "Italva",
            "Itaocara",
            "Itaperuna",
            "Laje do Muriaé",
            "Macaé",
            "Miracema",
            "Natividade",
            "Porciúncula",
            "Quissamã",
            "Santo Antônio de Pádua",
            "São Fidélis",
            "São Francisco de Itabapoana",
            "São João da Barra",
            "São José de Ubá",
            "Varre-Sai",
            "Outra cidade"
        ]
    )

    if cidade == "Outra cidade":
        cidade = st.text_input(
            "Informe sua cidade",
            placeholder="Digite sua cidade"
        )

    st.markdown("---")

    if st.button(
        "🩸 Cadastrar doador",
        type="primary",
        use_container_width=True
    ):

        if not nome:
            st.error("Digite seu nome completo.")

        elif data_nascimento is None:
            st.error("Informe sua data de nascimento.")

        elif data_nascimento > date.today():
            st.error("A data de nascimento não pode ser futura.")

        elif not cpf:
            st.error("Digite seu CPF.")

        elif not email:
            st.error("Digite o email.")

        elif not telefone:
            st.error("Digite seu telefone.")

        elif not cidade or cidade == "Selecione sua cidade":
            st.error("Informe sua cidade.")

        elif tipo_sanguineo == "Selecione":
            st.error("Selecione seu tipo sanguíneo.")

        else:
            conexao = None
            comando_sql = None

            try:
                conexao = conectar()
                comando_sql = conexao.cursor()

                comando = """
                    INSERT INTO tb_doador
                    VALUES (NULL, %s, %s, %s, %s, %s, %s, %s, %s)
                """

                valores = (
                    nome,
                    data_nascimento,
                    cpf,
                    email,
                    ddd,
                    telefone,
                    tipo_sanguineo,
                    cidade
                )

                comando_sql.execute(comando, valores)
                conexao.commit()

                st.success("Cadastro realizado com sucesso! ❤️")

            except mysql.connector.Error as erro:
                st.error(f"Erro ao cadastrar: {erro}")

            finally:
                if comando_sql:
                    comando_sql.close()

                if conexao and conexao.is_connected():
                    conexao.close()
