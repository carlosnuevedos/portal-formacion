import streamlit as st
import streamlit.components.v1 as components

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(
    page_title="Portal de Formación | Azentis",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- ESTILOS PERSONALIZADOS ---
st.markdown(
    """
    <style>
    .main-header {
        background: linear-gradient(90deg, #0b1f3a 0%, #163a63 100%);
        padding: 1.2rem 1.8rem;
        border-radius: 12px;
        border-left: 6px solid #f59e0b;
        color: white;
        margin-bottom: 1.5rem;
    }
    .main-header h1 {
        margin: 0;
        font-size: 1.8rem;
        color: #ffffff;
    }
    .main-header p {
        margin: 0.3rem 0 0 0;
        color: #cbd5e1;
        font-size: 0.95rem;
    }
    .lesson-card {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1.2rem;
        margin-top: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- CATÁLOGO DE VÍDEOS ---
# 'tipo': puede ser "youtube" o "drive" (en drive solo pon el ID del archivo en 'url')
CURSOS = {
    "Procedimientos Primera Planta": [
        {
            "id": "1",
            "titulo": "1. Compactación",
            "duracion": "1:07",
            "tipo": "drive",
            "url": "1Vw4icSBurgP-QoYaKqV0eInuvX9wBlzK",
            "descripcion": "Introducción general al procedimiento de compactación en la primera planta.",
            "puntos_clave": [
                "Contexto general del proceso de compactación.",
                "Herramientas implicadas: Systore y PalletLabel.",
            ],
        },
        {
            "id": "1.1",
            "titulo": "1.1 Acceder a compartimentos",
            "duracion": "0:19",
            "tipo": "drive",
            "url": "1YI8KG9wBHI4iczIsG_xOCxf0QRy5ACyC",  # Sustituir por tu enlace
            "descripcion": "Cómo acceder a ver el stock.",
            "puntos_clave": [
                "Entrar en la pantalla de compactación.",
                "Seleccionar la zona y aplicar el filtro correspondiente.",
            ],
        },
        {
            "id": "1.2",
            "titulo": "1.2 Aplicar filtros",
            "duracion": "4:56",
            "tipo": "drive",
            "url": "1ozERmVEK-C1W7E5pK-7ov4k3CPIbUHHn",
            "descripcion": "Paso previo para preparar y solicitar los pallets a compactar.",
            "puntos_clave": [
                "Comprobar los registros filtrados.",
                "Preparar la solicitud de pallets.",
            ],
        },
        {
            "id": "1.3",
            "titulo": "1.3 Pedir Pallets a la bahía 1149",
            "duracion": "2:17",
            "tipo": "drive",
            "url": "1WXUS7IqDLFaBnjT1zbKjvjIzxii9EU5v",
            "descripcion": "Procedimiento para solicitar pallets hacia la bahía 1149.",
            "puntos_clave": [
                "Verificar stock disponible antes de pedir.",
                "Confirmar destino en bahía 1149.",
            ],
        },
        {
            "id": "1.4",
            "titulo": "1.4 Revisar lo que viene a la bahía 1149",
            "duracion": "1:01",
            "tipo": "drive",
            "url": "1J7dHATZjCKWkIKhmP0TNmBPeZV9kmlIc",
            "descripcion": "Cómo comprobar los movimientos entrantes pendientes en la bahía 1149.",
            "puntos_clave": [
                "Revisar lista de tareas en curso.",
                "Detectar incidencias o retrasos.",
            ],
        },
        {
            "id": "1.5",
            "titulo": "1.5 Pasillo 1104",
            "duracion": "2:23",
            "tipo": "drive",
            "url": "1BQmniDwTHzrurGOf-nUgm4nGgKevQW7C",
            "descripcion": "Operativa específica para la gestión del pasillo 1104.",
            "puntos_clave": [
                "Comprobar ubicaciones libres en pasillo 1104.",
            ],
        },
        {
            "id": "1.6",
            "titulo": "1.6 Modificar pallets compactados y etiquetas",
            "duracion": "4:02",
            "tipo": "drive",
            "url": "16ZVJQoEZhVXP7ytxMK9FotGmuKAa6u5s",
            "descripcion": "Ajustes en Systore e impresión/actualización de etiquetas en PalletLabel.",
            "puntos_clave": [
                "Modificar cantidades en Systore.",
                "Generar e imprimir la nueva etiqueta en PalletLabel.",
            ],
        },
        {
            "id": "1.7",
            "titulo": "1.7 Rechazo",
            "duracion": "1:03",
            "tipo": "drive",
            "url": "1MICyJqGwbmcf-vsncaAg9y9cxRa45Sxr",
            "descripcion": "Qué hacer cuando un pallet debe ser rechazado durante la compactación.",
            "puntos_clave": [
                "Registrar el motivo del rechazo.",
                "Mover el pallet a la zona designada.",
            ],
        },
        {
            "id": "1.8",
            "titulo": "1.8 Hoja Control de Compactación",
            "duracion": "1:27",
            "tipo": "drive",
            "url": "1ytUTXpzBgMaHG9pm0F_EcU60cHxyHPIf",
            "descripcion": "Cómo rellenar correctamente el registro en la hoja de control.",
            "puntos_clave": [
                "Anotar fecha, turno y pallets compactados.",
            ],
        },
        {
            "id": "1.9",
            "titulo": "1.9 Resumen: Visión global",
            "duracion": "1:51",
            "tipo": "drive",
            "url": "1wHLSOidwgmVd-hTsbJxQ6Wf6qI8P5UoQ",
            "descripcion": "Repaso general de todo el flujo de trabajo de principio a fin.",
            "puntos_clave": [
                "Resumen del flujo Systore + PalletLabel + Hoja de control.",
            ],
        },
    ]
}

# --- BARRA LATERAL ---
with st.sidebar:
    # Si pones tu logo en assets/logo.png, descomenta la siguiente línea:
    # st.image("assets/logo.png", width=180)
    st.markdown("### 📚 Módulos de Formación")
    modulo_seleccionado = st.selectbox("Selecciona un módulo:", list(CURSOS.keys()))
    lecciones = CURSOS[modulo_seleccionado]

    # Buscador rápido dentro del módulo
    filtro = st.text_input("🔎 Buscar lección...", placeholder="Ej: 1149, etiquetas...")
    if filtro:
        lecciones_filtradas = [
            l for l in lecciones
            if filtro.lower() in l["titulo"].lower() or filtro.lower() in l["descripcion"].lower()
        ]
    else:
        lecciones_filtradas = lecciones

    if not lecciones_filtradas:
        st.warning("No hay lecciones que coincidan con tu búsqueda.")
        st.stop()

    titulos = [l["titulo"] for l in lecciones_filtradas]
    titulo_elegido = st.radio("Lecciones disponibles:", titulos)
    leccion_actual = next(l for l in lecciones_filtradas if l["titulo"] == titulo_elegido)

    st.divider()
    # Seguimiento de progreso en la sesión
    if "completadas" not in st.session_state:
        st.session_state.completadas = set()

    total_lecciones = sum(len(v) for v in CURSOS.values())
    progreso = len(st.session_state.completadas) / total_lecciones if total_lecciones else 0
    st.caption(f"Progreso en esta sesión: **{len(st.session_state.completadas)} / {total_lecciones}**")
    st.progress(progreso)

# --- CONTENIDO PRINCIPAL ---
st.markdown(
    f"""
    <div class="main-header">
        <h1>🎓 Portal de Formación</h1>
        <p>{modulo_seleccionado}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader(leccion_actual["titulo"])
st.caption(f"⏱️ Duración estimada: {leccion_actual['duracion']}")

# --- REPRODUCTOR DE VÍDEO ---
if leccion_actual["tipo"] == "youtube":
    st.video(leccion_actual["url"])
elif leccion_actual["tipo"] == "drive":
    file_id = leccion_actual["url"]
    if file_id == "PON_AQUI_EL_ID_DE_GOOGLE_DRIVE":
        st.info(
            "💡 Aquí aparecerá el vídeo de Google Drive cuando sustituyas "
            "`PON_AQUI_EL_ID_DE_GOOGLE_DRIVE` por el ID real del archivo."
        )
    else:
        embed_url = f"https://drive.google.com/file/d/{file_id}/preview"
        components.html(
            f"""
            <iframe src="{embed_url}"
                    width="100%" height="500"
                    style="border:none; border-radius:10px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);"
                    allow="autoplay; fullscreen">
            </iframe>
            """,
            height=515,
        )

# --- DESCRIPCIÓN Y PUNTOS CLAVE ---
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown(
        f"""
        <div class="lesson-card">
            <h4 style="margin-top:0;">📝 Descripción</h4>
            <p>{leccion_actual['descripcion']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown("#### ✅ Puntos clave")
    for punto in leccion_actual["puntos_clave"]:
        st.markdown(f"- {punto}")

    st.write("")
    ya_vista = leccion_actual["id"] in st.session_state.completadas
    if st.button(
        "✓ Lección completada" if ya_vista else "Marcar como completada",
        type="secondary" if ya_vista else "primary",
        use_container_width=True,
    ):
        if ya_vista:
            st.session_state.completadas.remove(leccion_actual["id"])
        else:
            st.session_state.completadas.add(leccion_actual["id"])
        st.rerun()
