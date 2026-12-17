import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Portal de Formación | Azentis",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 720px;
            padding-top: 1.2rem;
            padding-bottom: 2rem;
        }
        .video-player {
            width: 100%;
            max-width: 100%;
            border-radius: 12px;
            background: #000;
            display: block;
        }
        @media (max-width: 480px) {
            .block-container {
                padding-left: 0.75rem;
                padding-right: 0.75rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

CURSOS = [
    {
        "id": "1",
        "titulo": "1. Compactación",
        "duracion": "1:07",
        "tipo": "vimeo",
        "url": "1256321902",
    },
    # Añade aquí el resto de lecciones (por ejemplo 1.1 a 1.9):
    # {
    #     "id": "1.1",
    #     "titulo": "1.1 Filtros y acceso a compartimentos",
    #     "duracion": "0:45",
    #     "tipo": "vimeo",
    #     "url": "ID_DE_VIMEO_AQUI",
    # },
]


def _extraer_vimeo_id(valor: str) -> str:
    valor = valor.strip().split("?")[0].rstrip("/")
    return valor.split("/")[-1]


def render_video_leccion(leccion: dict, height_px: int = 250) -> None:
    tipo = leccion.get("tipo", "vimeo")
    url = leccion.get("url", "").strip()

    if not url:
        st.info("Este vídeo aún no tiene enlace configurado.")
        return

    if tipo == "vimeo":
        vimeo_id = _extraer_vimeo_id(url)
        embed_url = (
            f"https://player.vimeo.com/video/{vimeo_id}"
            f"?badge=0&autopause=0&player_id=0&app_id=58479"
        )
        html = f"""
        <div style="
            width: 100%;
            max-width: 100%;
            border-radius: 12px;
            overflow: hidden;
            background: #000;
        ">
            <div style="position: relative; padding-bottom: 56.25%; height: 0;">
                <iframe
                    src="{embed_url}"
                    style="
                        position: absolute;
                        top: 0;
                        left: 0;
                        width: 100%;
                        height: 100%;
                        border: 0;
                    "
                    allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media; web-share"
                    referrerpolicy="strict-origin-when-cross-origin"
                    title="{leccion.get('titulo', 'Vídeo de formación')}"
                ></iframe>
            </div>
        </div>
        """
        components.html(html, height=height_px, scrolling=False)

    elif tipo == "mp4":
        st.markdown(
            f"""
            <video class="video-player" controls playsinline preload="metadata">
                <source src="{url}" type="video/mp4">
            </video>
            """,
            unsafe_allow_html=True,
        )

    elif tipo == "drive":
        embed_url = f"https://drive.google.com/file/d/{url}/preview"
        components.html(
            f"""
            <iframe src="{embed_url}" width="100%" height="{height_px}"
                    style="border:0; border-radius:12px;" allow="autoplay"></iframe>
            """,
            height=height_px,
            scrolling=False,
        )

    else:
        st.warning(f"Tipo de vídeo no soportado: {tipo}")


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

render_video_leccion(leccion_actual, height_px=250)

st.write("")
col_prev, col_next = st.columns(2)

with col_prev:
    if st.button(
        "⬅️ Anterior",
        use_container_width=True,
        disabled=(indice_actual == 0),
    ):
        st.session_state.indice_leccion -= 1
        st.rerun()

with col_next:
    if st.button(
        "Siguiente ➡️",
        use_container_width=True,
        disabled=(indice_actual >= len(CURSOS) - 1),
    ):
        st.session_state.indice_leccion += 1
        st.rerun()
