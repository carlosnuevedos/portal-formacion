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
        embed_url = (
            f"https://player.vimeo.com/video/{vimeo_id}"
            f"?badge=0&autopause=0&player_id=0&app_id=58479"
        )
        # Calculamos la altura en función del ancho real del contenedor para que ocupe todo el ancho
        # sin encogerse en 400px ni dejar franjas gigantes en PC.
        html = f"""
        <div id="vimeo-wrapper" style="width: 100%; margin: 0; padding: 0;">
            <iframe
                id="vimeo-frame"
                src="{embed_url}"
                style="
                    width: 100%;
                    height: 225px;
                    border: 0;
                    border-radius: 12px;
                    background: #000;
                    display: block;
                "
                allow="autoplay; fullscreen; picture-in-picture; clipboard-write; encrypted-media; web-share"
                referrerpolicy="strict-origin-when-cross-origin"
                title="{leccion.get('titulo', 'Vídeo de formación')}"
            ></iframe>
        </div>
        <script>
            (function() {{
                const frame = document.getElementById("vimeo-frame");
                const wrapper = document.getElementById("vimeo-wrapper");
                function ajustarAltura() {{
                    if (!frame || !wrapper) return;
                    const ancho = wrapper.clientWidth || document.documentElement.clientWidth || 360;
                    const alto = Math.round(ancho * 9 / 16);
                    frame.style.height = alto + "px";
                    if (window.frameElement) {{
                        window.frameElement.style.height = (alto + 12) + "px";
                    }}
                }}
                ajustarAltura();
                window.addEventListener("resize", ajustarAltura);
                setTimeout(ajustarAltura, 300);
            }})();
        </script>
        """
        components.html(html, height=250, scrolling=False)

    elif tipo == "mp4":
        st.markdown(
            f"""
            <video controls playsinline preload="metadata"
                   style="width: 100%; border-radius: 12px; background: #000; display: block;">
                <source src="{url}" type="video/mp4">
            </video>
            """,
            unsafe_allow_html=True,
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
