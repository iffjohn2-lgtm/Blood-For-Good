
from html import escape
from urllib.parse import quote_plus

import pandas as pd
import streamlit as st

try:
    import folium
    from streamlit_folium import st_folium
    MAPA_DISPONIVEL = True
except ImportError:
    MAPA_DISPONIVEL = False

try:
    from geopy.geocoders import Nominatim
    GEOCODIFICACAO_DISPONIVEL = True
except ImportError:
    GEOCODIFICACAO_DISPONIVEL = False


PONTOS_DOACAO = [
    {
        "nome": "Hemocentro Regional de Campos (HRC)",
        "cidade": "Campos dos Goytacazes",
        "regiao": "Norte Fluminense",
        "local": "Rua Rocha Leão, nº 2, Caju",
        "endereco": "Rua Rocha Leão, 2, Caju, Campos dos Goytacazes, RJ, Brasil",
        "horario": "Todos os dias, 7h às 18h",
        "contato": "Coletas externas: (22) 98173-0463 ou (22) 98175-2599",
        "obs": "Atende unidades de saúde da região Norte Fluminense. Confirme os detalhes diretamente com o serviço.",
        "lat": -21.76,
        "lon": -41.33,
    },
    {
        "nome": "Serviço Municipal de Hemoterapia de Macaé",
        "cidade": "Macaé",
        "regiao": "Norte Fluminense",
        "local": "Rua Doutor Bueno, nº 40, Centro — anexo ao Hospital São João Batista",
        "endereco": "Rua Doutor Bueno, 40, Centro, Macaé, RJ, 27913-190, Brasil",
        "horario": "Segunda a sexta, 7h30 às 12h30, exceto feriados",
        "contato": "(22) 2796-1756 · hemoterapia@macae.rj.gov.br",
        "obs": "Verifique agendamento, horário e disponibilidade antes de se deslocar.",
        "lat": -22.37,
        "lon": -41.79,
    },
    {
        "nome": "Hemocentro Regional de Santo Antônio de Pádua (Hemopádua)",
        "cidade": "Santo Antônio de Pádua",
        "regiao": "Noroeste Fluminense",
        "local": "Avenida João Jasbick, s/nº, Aeroporto — ao lado do Hospital Hélio Montezano",
        "endereco": "Avenida João Jasbick, Aeroporto, Santo Antônio de Pádua, RJ, Brasil",
        "horario": "Segunda a sexta, 7h às 14h",
        "contato": "(22) 98807-7908 · Disque-Sangue: 0800 282 0708",
        "obs": "Atende municípios do Noroeste Fluminense, incluindo Italva e Itaperuna. Confirme o atendimento com a unidade.",
        "lat": -21.54,
        "lon": -42.18,
    },
    {
        "nome": "Núcleo de Hemoterapia do Hospital São José do Avaí",
        "cidade": "Itaperuna",
        "regiao": "Noroeste Fluminense",
        "local": "Hospital São José do Avaí, Rua Coronel Luiz Ferraz, nº 397, Centro",
        "endereco": "Rua Coronel Luiz Ferraz, 397, Centro, Itaperuna, RJ, 28300-000, Brasil",
        "horario": "Segunda a sexta, 7h às 12h",
        "contato": "(22) 3824-9259",
        "obs": "Unidade de coleta e transfusão vinculada à rede hemoterápica regional.",
        "lat": -21.20207,
        "lon": -41.88987,
    },
]


@st.cache_data(show_spinner=False, ttl=86400)
def _localizar_endereco(endereco):
    if not GEOCODIFICACAO_DISPONIVEL:
        return None
    try:
        geocoder = Nominatim(user_agent="blood-for-good", timeout=8)
        local = geocoder.geocode(endereco, country_codes="br")
        if local:
            return float(local.latitude), float(local.longitude)
    except Exception:
        return None
    return None


def _coordenadas(ponto):
    resultado = _localizar_endereco(ponto["endereco"])
    if resultado:
        return resultado[0], resultado[1], True
    return ponto["lat"], ponto["lon"], False


def _link_google_maps(ponto):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(ponto["endereco"])


def exibir_geolocalizacao():
    """Renderiza filtros, mapa e lista de pontos de doação."""
    st.markdown("## Pontos de doação")
    st.write("Encontre serviços de hemoterapia no Norte e Noroeste Fluminense.")

    regiao = st.selectbox(
        "Filtrar por região",
        ["Todas", "Norte Fluminense", "Noroeste Fluminense"],
        key="mapa_filtro_regiao",
    )
    pontos = [p for p in PONTOS_DOACAO if regiao == "Todas" or p["regiao"] == regiao]

    with st.spinner("Preparando os pontos no mapa..."):
        locais = [(p, *_coordenadas(p)) for p in pontos]
        if MAPA_DISPONIVEL and locais:
            mapa = folium.Map(
                location=[
                    sum(item[1] for item in locais) / len(locais),
                    sum(item[2] for item in locais) / len(locais),
                ],
                zoom_start=8 if regiao == "Todas" else 10,
                tiles="OpenStreetMap",
                control_scale=True,
            )
            for ponto, latitude, longitude, _ in locais:
                nome = escape(ponto["nome"])
                cidade = escape(ponto["cidade"])
                endereco = escape(ponto["local"])
                horario = escape(ponto["horario"])
                popup_html = (
                    f"<b>{nome}</b><br>{cidade}<br>{endereco}<br>"
                    f"<b>Horário informado:</b> {horario}"
                )
                folium.Marker(
                    [latitude, longitude],
                    popup=folium.Popup(popup_html, max_width=300),
                    tooltip=nome,
                    icon=folium.Icon(color="red", icon="heart", prefix="fa"),
                ).add_to(mapa)
            st_folium(mapa, height=460, use_container_width=True, returned_objects=[])
        elif locais:
            st.warning(
                "O mapa interativo precisa das bibliotecas folium e streamlit-folium. "
                "Exiba o mapa simplificado abaixo ou instale essas dependências no ambiente."
            )
            st.map(pd.DataFrame({"lat": [x[1] for x in locais], "lon": [x[2] for x in locais]}))

    st.caption(
        "As coordenadas podem ser aproximadas. Horários, endereços e contatos podem mudar; "
        "confirme as informações com o serviço antes de ir."
    )
    st.divider()

    for ponto in pontos:
        st.markdown(f"### {ponto['nome']}")
        st.write(f"**Cidade:** {ponto['cidade']} — {ponto['regiao']}")
        st.write(f"**Endereço:** {ponto['local']}")
        st.write(f"**Horário informado:** {ponto['horario']}")
        st.write(f"**Contato:** {ponto['contato']}")
        st.write(ponto["obs"])
        st.markdown(f"[Abrir localização no Google Maps]({_link_google_maps(ponto)})")
        st.divider()
