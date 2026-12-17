import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Portal de Formación | Azentis",
    page_icon="🎓",
)

CURSOS = [
    {
        "id": "1",
        "titulo": "1. Compactación",
        "duracion": "1:07",
        "tipo": "vimeo",
        "url": "1256321902",
    },
]


def _extraer_vimeo_id(valor: str) -> str:
    valor = valor.strip().split("?")[0].rstrip("/")
    return valor.split("/")[-1]


def render_video_leccion(leccion: dict) -> None:
    tipo = leccion.get("tipo", "vimeo")
    url = leccion.get("url", "").strip()

    if not url:
        st.info("Este vídeo aún no tiene enlace configurado.")
        return

    if tipo == "vimeo":
        vimeo_id = _extraer_vimeo_id(url)
        embed_url = f"https://player.vimeo.com/video/{vimeo_id}"
        components.html(
            f'<iframe src="{embed_url}" width="100%" height="315" frameborder="0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>',
            height=330,
        )


if "indice_leccion" not in st.session_state:
    st.session_state.indice_leccion = 0

titulos = [c["titulo"] for c in CURSOS]

with st.sidebar:
    st.header("Lecciones")
    seleccion_sidebar = st.selectbox(
        "Ir a lección",
        options=range(len(CURSOS)),
        format_func=lambda i: titulos[i],
        index=st.session_state.indice_leccion,
        key="selector_sidebar",
    )
    if seleccion_sidebar != st.session_state.indice_leccion:
        st.session_state.indice_leccion = seleccion_sidebar
        st.rerun()

indice_actual = st.session_state.indice_leccion
leccion_actual = CURSOS[indice_actual]

st.subheader(leccion_actual["titulo"])
if leccion_actual.get("duracion"):
    st.caption(f"⏱️ Duración estimada: {leccion_actual['duracion']}")

render_video_leccion(leccion_actual)

col_prev, col_next = st.columns(2)

with col_prev:
    if st.button("⬅️ Anterior", disabled=(indice_actual == 0)):
        st.session_state.indice_leccion -= 1
        st.rerun()

with col_next:
    if st.button("Siguiente ➡️", disabled=(indice_actual >= len(CURSOS) - 1)):
        st.session_state.indice_leccion += 1
        st.rerun()
