
def avaliar_triagem(respostas):

    impedimentos = []
    avaliacao = []
    orientacoes = []

    idade = respostas.get(0)

    if idade == "Menos de 16 anos":
        impedimentos.append(
            "Idade abaixo do requisito habitual."
        )

    elif idade == "16 a 17 anos":
        orientacoes.append(
            "É necessária a autorização do responsável legal."
        )

    elif idade in ["60 a 69 anos", "70 anos ou mais"]:
        avaliacao.append(
            "É necessário verificar os critérios de idade "
            "e o histórico de doações."
        )

    elif idade != "18 a 59 anos":
        avaliacao.append(
            "É necessário confirmar a idade."
        )

    if respostas.get(1) == "Não":
        impedimentos.append(
            "Peso abaixo do requisito habitual de 50 kg."
        )

    elif respostas.get(1) != "Sim":
        avaliacao.append(
            "É necessário confirmar o peso."
        )

    if respostas.get(2) == "Não":
        impedimentos.append(
            "É necessário estar em boas condições de saúde."
        )

    elif respostas.get(2) != "Sim":
        avaliacao.append(
            "É necessário verificar as condições de saúde."
        )

    if respostas.get(3) != "Não":
        avaliacao.append(
            "Condições crônicas precisam de avaliação individual."
        )

    if respostas.get(4) != "Não":
        avaliacao.append(
            "O histórico de infecções precisa ser avaliado."
        )

    if respostas.get(5) != "Não":
        avaliacao.append(
            "O uso de medicamentos precisa ser avaliado."
        )

    if respostas.get(6) != "Não":
        avaliacao.append(
            "É necessário verificar a data e as condições "
            "da tatuagem ou do piercing."
        )

    if respostas.get(7) != "Não":
        avaliacao.append(
            "É necessário verificar o tipo e a data da cirurgia."
        )

    if respostas.get(8) not in ["Não", "Não se aplica"]:
        avaliacao.append(
            "É necessário verificar os critérios relacionados "
            "à gestação, amamentação ou parto."
        )

    ultima_doacao = respostas.get(9)

    if ultima_doacao == "Há menos de 2 meses":
        impedimentos.append(
            "O intervalo habitual entre doações ainda não foi atingido."
        )

    elif ultima_doacao not in ["Nunca doei", "Há mais de 3 meses"]:
        avaliacao.append(
            "É necessário confirmar o intervalo entre doações."
        )

    if impedimentos:
        resultado = "impedimento"

    elif avaliacao:
        resultado = "avaliacao"

    else:
        resultado = "sem_impedimentos"

    return resultado, impedimentos + avaliacao + orientacoes
