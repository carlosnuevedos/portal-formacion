from pathlib import Path
import time
import streamlit as st
import streamlit.components.v1 as components

TITULO_PORTAL = "FORMACIÓN PERSAN SILO 1ª PLANTA"
LOGO_FILENAME = "AZENTIS-SIN-FONDO.png"

_logo_file = Path(LOGO_FILENAME)
_page_icon = str(_logo_file) if _logo_file.exists() else "📦"

st.set_page_config(
    page_title=TITULO_PORTAL,
    page_icon=_page_icon,
    layout="wide",
    initial_sidebar_state="collapsed",
)

MODULOS = [
    {
        "id": "compactacion",
        "codigo": "MOD-01",
        "titulo": "COMPACTACIÓN",
        "subtitulo": "Systore · PalletLabel · Bahía 1149 · Pasillo 1104 · Hoja de control",
        "estado": "Activo",
        "lecciones": [
            {"id": "1", "titulo": "1. Introducción a compactación", "duracion": "1:07", "tipo": "vimeo", "url": "1256321902"},
            {"id": "1.1", "titulo": "1.1 Acceder a compartimentos", "duracion": "0:19", "tipo": "vimeo", "url": "1256325719"},
            {"id": "1.2", "titulo": "1.2 Aplicar filtros", "duracion": "4:56", "tipo": "vimeo", "url": "1256325707"},
            {"id": "1.3", "titulo": "1.3 Pedir pallets a la bahía 1149", "duracion": "2:17", "tipo": "vimeo", "url": "1256325709"},
            {"id": "1.4", "titulo": "1.4 Revisar lo que viene a la bahía 1149", "duracion": "1:01", "tipo": "vimeo", "url": "1256325700"},
            {"id": "1.5", "titulo": "1.5 Pasillo 1104", "duracion": "2:23", "tipo": "vimeo", "url": "1256325708"},
            {"id": "1.6", "titulo": "1.6 Modificar pallets compactados y etiquetas", "duracion": "4:02", "tipo": "vimeo", "url": "1256325689"},
            {"id": "1.7", "titulo": "1.7 Rechazo", "duracion": "1:03", "tipo": "vimeo", "url": "1256325688"},
            {"id": "1.8", "titulo": "1.8 Hoja Control de compactación", "duracion": "1:27", "tipo": "vimeo", "url": "1256325690"},
            {"id": "1.9", "titulo": "1.9 Resumen Visión Global", "duracion": "1:51", "tipo": "vimeo", "url": "1256325687"},
        ],
    },
]

CUESTIONARIO_COMPACTACION = [
    {
        "q": "1. ¿Cuáles son las credenciales de acceso a Systore indicadas en el manual?",
        "opts": [
            "A) Usuario admin / Contraseña 1234",
            "B) Usuario expsilo / Contraseña 12345",
            "C) Usuario compacta / Contraseña 1149",
            "D) Usuario azentis / Contraseña 0000",
        ],
        "ans": 1,
        "tip": "Credenciales indicadas: expsilo / 12345.",
    },
    {
        "q": "2. ¿Qué dos pestañas de Systore se usan con mayor frecuencia en el día a día?",
        "opts": [
            "A) Diagnóstico y Configuración",
            "B) Layout y Diagnóstico",
            "C) Principal y Gestiones",
            "D) Configuración y Comandos",
        ],
        "ans": 2,
        "tip": "Principal y Gestiones (apoyadas por Comandos).",
    },
    {
        "q": "3. ¿Qué es una compactación en el contexto del procedimiento?",
        "opts": [
            "A) Crear un código SSCC nuevo para un pedido urgente",
            "B) Trasvasar cajas de un pallet a otro para eliminarlo o completarlo",
            "C) Bloquear por calidad los pallets de los pasillos 1 a 8",
            "D) Cambiar un pallet europeo a media paleta en el silo",
        ],
        "ans": 1,
        "tip": "Trasvase de cajas entre pallets para completar o eliminar.",
    },
    {
        "q": "4. ¿Qué ruta abre el stock del almacén sin filtros?",
        "opts": [
            "A) Pestaña Principal → Botón Rechazo",
            "B) Pestaña Gestiones → Botón Compartimentos",
            "C) Pestaña Layout → Botón Celdas",
            "D) Pestaña Comandos → Botón Inventario",
        ],
        "ans": 1,
        "tip": "Gestiones → Compartimentos.",
    },
    {
        "q": "5. ¿Qué filtro se aplica en la columna Pedido antes de compactar?",
        "opts": [
            "A) Igual a 100",
            "B) Diferente de null",
            "C) Igual a blanco (vacío)",
            "D) Superior a 8",
        ],
        "ans": 2,
        "tip": "No se manipulan pallets asignados a pedido.",
    },
    {
        "q": "6. ¿Qué significa filtrar % llenado como inferior a 100?",
        "opts": [
            "A) Ver solo pallets bloqueados",
            "B) Ver pallets que no están llenos ('restos')",
            "C) Ver únicamente medias paletas 2DP",
            "D) Excluir los pasillos del 1 al 8",
        ],
        "ans": 1,
        "tip": "Filtra los restos para completarlos o eliminarlos.",
    },
    {
        "q": "7. En Confección, ¿qué combinación de condiciones se usa para filtrar restos o en blanco?",
        "opts": [
            "A) Igual a espacio Or igual a 3",
            "B) Igual a espacio And diferente de 3",
            "C) Superior a 3 Or null",
            "D) Diferente de 2DP",
        ],
        "ans": 0,
        "tip": "Espacio o 3 con operador Or.",
    },
    {
        "q": "8. ¿Qué valor se selecciona en Estado del material para excluir pallets bloqueados?",
        "opts": [
            "A) BL01 - Bloqueo 01",
            "B) OBSOL",
            "C) (non impostato)",
            "D) BLIP",
        ],
        "ans": 2,
        "tip": "Excluye bloqueos (BL01–BL04, OBSOL, etc.).",
    },
    {
        "q": "9. ¿Por qué se filtra Pasillo como inferior o igual a 8?",
        "opts": [
            "A) Porque solo interesan los traslos (pasillos 1 al 8) manipulables",
            "B) Porque el pasillo 1104 está fuera de ese rango",
            "C) Para ver únicamente los pedidos pendientes de muelle",
            "D) Para ocultar los pallets de confección 3",
        ],
        "ans": 0,
        "tip": "Solo los traslos 1–8 son los que se piden para compactar.",
    },
    {
        "q": "10. ¿Qué regla es obligatoria al ordenar por la columna artículo?",
        "opts": [
            "A) Compactar siempre referencias distintas si son del mismo lote",
            "B) No mover cajas de referencias diferentes entre pallets",
            "C) Priorizar siempre las 2DP por encima de los EU",
            "D) Filtrar primero por Fecha movimentación",
        ],
        "ans": 1,
        "tip": "Nunca mezclar referencias distintas.",
    },
    {
        "q": "11. ¿Qué son las compactaciones llamadas -1 (2DP)?",
        "opts": [
            "A) Pallets europeos con error de etiqueta",
            "B) Compactaciones de medias paletas (2DP), donde dos conforman una UDC",
            "C) Salidas manuales sin causal",
            "D) Eliminaciones de UDC en la bahía 1108",
        ],
        "ans": 1,
        "tip": "Dos medias paletas equivalen a un hueco/UDC; tienen cupo diario.",
    },
    {
        "q": "12. Si seleccionas dos pallets de la misma referencia con la MISMA confección, ¿qué comando usas?",
        "opts": [
            "A) Inmediato Udc",
            "B) Compactación Udc",
            "C) Elimina Udc",
            "D) Cambia Celda",
        ],
        "ans": 1,
        "tip": "Misma confección (3 o blanco) → Compactación Udc.",
    },
    {
        "q": "13. Si tienen CONFECCIONES diferentes (p. ej. 3 y en blanco), ¿qué debes hacer?",
        "opts": [
            "A) Inmediato Udc, comprobar Bahía 1149 y Pasillo 1104, y cambiar causal a COMPA",
            "B) Compactación Udc y dejar MANUA - Salida inmediata",
            "C) Pulsar Detención de línea",
            "D) Reimprimir la etiqueta antes de pedirlos",
        ],
        "ans": 0,
        "tip": "Cambiar el causal a COMPA - Trasvase compactación.",
    },
    {
        "q": "14. ¿Dónde se revisan las peticiones a 1149 y qué indica una línea en verde?",
        "opts": [
            "A) En Compartimentos; verde = bloqueada",
            "B) En Operaciones a ejecutar (Bahía 1149); verde = misión ya ejecutada",
            "C) En PalletLabel; verde = etiqueta impresa",
            "D) En Ingreso; verde = ya en el silo",
        ],
        "ans": 1,
        "tip": "En verde ya está ejecutada y el robot va a por ella.",
    },
    {
        "q": "15. ¿Qué ocurre si intentas detener una misión en verde con Detención de línea?",
        "opts": [
            "A) Se cancela y vuelve al silo",
            "B) Ya no se puede detener porque está ejecutada",
            "C) Cambia automáticamente a COMPA",
            "D) Se elimina la UDC",
        ],
        "ans": 1,
        "tip": "Solo se pueden detener las misiones aún no ejecutadas.",
    },
    {
        "q": "16. ¿Cuál es la ruta para consultar los pallets en el pasillo virtual 1104?",
        "opts": [
            "A) Principal → Ingreso → Entrada inmediata → (...) → filtrar Pasillo a 1104",
            "B) Gestiones → Misiones → filtrar 1104",
            "C) Layout → Picking → 1108",
            "D) Diagnóstico → Comandos → 1149",
        ],
        "ans": 0,
        "tip": "Ingreso → Entrada inmediata → (...) en Código Udc → Pasillo 1104.",
    },
    {
        "q": "17. Si un pallet tenía 48 cajas, le quitas 27 y queda de resto, ¿qué debes poner?",
        "opts": [
            "A) Nueva existencia = 27 y sin confección",
            "B) Nueva existencia = 21, INTRO, confección 3 y Confirmación operación",
            "C) Nueva existencia = 0 y Elimina Udc",
            "D) Nueva existencia = 100 y Bypass Control Tolerancia",
        ],
        "ans": 1,
        "tip": "48 - 27 = 21, INTRO, confección 3 (resto) y confirmar.",
    },
    {
        "q": "18. En PalletLabel, ¿qué sección se abre para buscar por SSCC y editar la etiqueta?",
        "opts": [
            "A) Administración",
            "B) Calidad",
            "C) Producción GS1+DM",
            "D) Ver log",
        ],
        "ans": 2,
        "tip": "Producción GS1+DM → Buscar → Editar → Guardar e imprimir.",
    },
    {
        "q": "19. Ante un rechazo en el arco de entrada, ¿qué comando permite revisar y reintentar?",
        "opts": [
            "A) Principal → Rechazo → Reintenta Ingreso (y Bypass/Fleje si aplica)",
            "B) Gestiones → Celdas → Elimina Udc",
            "C) Principal → Salida → Configura bahías/plazas",
            "D) Gestiones → Expediciones → Confirma",
        ],
        "ans": 0,
        "tip": "Reintenta Ingreso + Bypass Control Tolerancia / Fleje si procede.",
    },
    {
        "q": "20. En la Hoja de Control, ¿qué letras se anotan en CAJAS para completo, resto y eliminado?",
        "opts": [
            "A) F, P, B",
            "B) C, R, X",
            "C) OK, M, E",
            "D) U, S, N",
        ],
        "ans": 1,
        "tip": "C = completo, R = resto, X = eliminado.",
    },
]

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
            -webkit-tap-highlight-color: transparent;
        }

        .stApp {
            background:
                radial-gradient(circle at 10% 6%, rgba(14, 165, 233, 0.14), transparent 36%),
                radial-gradient(circle at 90% 15%, rgba(2, 132, 199, 0.10), transparent 34%),
                linear-gradient(180deg, #eef2f7 0%, #e4ebf3 55%, #edf2f7 100%);
            color: #0f172a;
        }

        .block-container {
            max-width: 1380px;
            padding-top: 1.4rem;
            padding-bottom: 4rem;
        }

        [data-testid="stHorizontalBlock"] {
            gap: 1.25rem;
            margin-bottom: 1.0rem;
        }

        .portal-banner {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 22px;
            padding: 20px 26px;
            border-radius: 22px;
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(15, 23, 42, 0.10);
            box-shadow: 0 16px 36px rgba(15, 23, 42, 0.08);
            margin-bottom: 1.6rem;
        }
        .portal-eyebrow {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: #0284c7;
            margin-bottom: 5px;
        }
        .portal-title {
            font-size: clamp(1.3rem, 2.9vw, 2.15rem);
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #0f172a;
            margin: 0;
            line-height: 1.12;
        }
        .portal-chip {
            padding: 7px 13px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            color: #0369a1;
            background: #e0f2fe;
            border: 1px solid #bae6fd;
            white-space: nowrap;
        }

        .access-shell {
            background: rgba(255, 255, 255, 0.88);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(15, 23, 42, 0.10);
            border-radius: 24px;
            padding: 24px;
            box-shadow: 0 18px 42px rgba(15, 23, 42, 0.08);
            margin-bottom: 1.4rem;
        }
        .access-top {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-end;
            justify-content: space-between;
            gap: 12px;
            padding-bottom: 16px;
            margin-bottom: 18px;
            border-bottom: 1px solid rgba(15, 23, 42, 0.10);
        }
        .access-heading {
            font-size: 1.45rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0;
        }
        .access-desc {
            color: #475569;
            font-size: 0.92rem;
            margin: 4px 0 0 0;
        }

        /* Ventana flotante / panel lateral de cuestionario */
        .quiz-float-card {
            position: sticky;
            top: 4.4rem;
            background: rgba(255, 255, 255, 0.96);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(2, 132, 199, 0.28);
            border-radius: 22px;
            padding: 18px 20px;
            box-shadow: 0 20px 44px rgba(15, 23, 42, 0.13);
            max-height: calc(100vh - 5.6rem);
            overflow-y: auto;
        }
        .quiz-badge-draft {
            display: inline-block;
            font-size: 0.7rem;
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #b45309;
            background: #fef3c7;
            border: 1px solid #fcd34d;
            border-radius: 999px;
            padding: 3px 9px;
            margin-bottom: 8px;
        }
        .quiz-q-title {
            font-size: 0.95rem;
            font-weight: 700;
            color: #0f172a;
            margin: 8px 0 10px 0;
            line-height: 1.35;
        }

        .section-card {
            background: #ffffff;
            border: 1px solid rgba(2, 132, 199, 0.22);
            border-radius: 20px;
            padding: 20px 22px;
            margin-bottom: 1.0rem;
            box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
        }
        .section-card.locked {
            background: #f8fafc;
            border: 1.5px dashed #cbd5e1;
            box-shadow: none;
        }
        .section-meta {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 8px;
            margin-bottom: 8px;
        }
        .section-code {
            font-size: 0.74rem;
            font-weight: 800;
            letter-spacing: 0.1em;
            color: #0284c7;
        }
        .section-badge {
            font-size: 0.72rem;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 999px;
            background: #dcfce7;
            color: #15803d;
            border: 1px solid #86efac;
        }
        .section-badge.muted {
            background: #e2e8f0;
            color: #475569;
            border-color: #cbd5e1;
        }
        .section-title {
            font-size: 1.2rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0 0 6px 0;
        }
        .section-sub {
            font-size: 0.87rem;
            color: #475569;
            margin: 0 0 10px 0;
        }

        .lesson-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 14px;
            padding: 12px 16px;
            margin-bottom: 0.65rem;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        }
        .lesson-row.done {
            border-color: #4ade80;
            background: #f0fdf4;
        }
        .lesson-title {
            font-weight: 600;
            color: #0f172a;
            font-size: 0.93rem;
        }
        .lesson-tag {
            font-size: 0.77rem;
            color: #475569;
            white-space: nowrap;
        }

        .player-shell {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 20px;
            padding: 14px;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
            margin-bottom: 1.0rem;
        }

        .stButton > button,
        .stButton > button:focus,
        .stButton > button:focus-visible,
        .stButton > button:active {
            border-radius: 12px !important;
            font-weight: 600 !important;
            border: 1px solid #cbd5e1 !important;
            background: #ffffff !important;
            color: #0f172a !important;
            outline: none !important;
            box-shadow: none !important;
        }
        .stButton > button[kind="primary"],
        .stButton > button[kind="primary"]:focus,
        .stButton > button[kind="primary"]:focus-visible,
        .stButton > button[kind="primary"]:active {
            background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 18px rgba(2, 132, 199, 0.24) !important;
        }
        @media (hover: hover) {
            .stButton > button:hover:not(:disabled) {
                border-color: #0284c7 !important;
                background: #f0f9ff !important;
            }
            .stButton > button[kind="primary"]:hover:not(:disabled) {
                background: linear-gradient(135deg, #0369a1 0%, #075985 100%) !important;
                color: #ffffff !important;
            }
        }

        @media (max-width: 900px) {
            .quiz-float-card {
                position: static;
                max-height: none;
                margin-top: 1.2rem;
            }
        }
        @media (max-width: 680px) {
            .portal-banner {
                flex-direction: column;
                align-items: flex-start;
                padding: 16px;
                margin-bottom: 1.2rem;
            }
            .access-shell {
                padding: 16px;
                border-radius: 18px;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def _extraer_vimeo_id(valor: str) -> str:
    valor = valor.strip().split("?")[0].rstrip("/")
    return valor.split("/")[-1]


def _parsear_duracion_seg(leccion: dict) -> int:
    if leccion.get("duracion_seg"):
        return int(leccion["duracion_seg"])
    texto = (leccion.get("duracion") or "").strip()
    if ":" in texto:
        partes = texto.split(":")
        try:
            return int(partes[0]) * 60 + int(partes[1])
        except ValueError:
            return 0
    return 0


def _render_logo() -> None:
    if _logo_file.exists():
        st.image(str(_logo_file), width=128)
    else:
        st.markdown(
            """
            <div style="
                padding: 10px 14px;
                border-radius: 12px;
                border: 1px dashed #94a3b8;
                color: #475569;
                font-size: 0.78rem;
            ">
                AZENTIS-SIN-FONDO.png
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_header() -> None:
    st.markdown('<div class="portal-banner">', unsafe_allow_html=True)
    col_logo, col_title, col_chip = st.columns([1.2, 5.6, 2.2], gap="large", vertical_alignment="center")
    with col_logo:
        _render_logo()
    with col_title:
        st.markdown(
            f"""
            <div class="portal-eyebrow">Azentis Logística</div>
            <h1 class="portal-title">{TITULO_PORTAL}</h1>
            """,
            unsafe_allow_html=True,
        )
    with col_chip:
        total_lecciones = sum(len(m["lecciones"]) for m in MODULOS)
        st.markdown(
            f'<div style="text-align:right;"><span class="portal-chip">{len(MODULOS)} sección · {total_lecciones} vídeos · Test 20p</span></div>',
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def _render_video_vimeo(url: str) -> None:
    vimeo_id = _extraer_vimeo_id(url)
    if not vimeo_id:
        st.info("Este vídeo aún no tiene enlace configurado.")
        return
    embed_url = f"https://player.vimeo.com/video/{vimeo_id}"
    st.markdown('<div class="player-shell">', unsafe_allow_html=True)
    components.html(
        f'<iframe src="{embed_url}" width="100%" height="315" frameborder="0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen style="border-radius:12px;"></iframe>',
        height=330,
    )
    st.markdown("</div>", unsafe_allow_html=True)


def _init_state() -> None:
    st.session_state.setdefault("vista", "inicio")
    st.session_state.setdefault("modulo_idx", 0)
    st.session_state.setdefault("leccion_idx", 0)
    st.session_state.setdefault("completadas", set())
    st.session_state.setdefault("tiempo_acumulado", {})
    st.session_state.setdefault("ultimo_tick", {})
    st.session_state.setdefault("quiz_abierto", True)
    st.session_state.setdefault("quiz_idx", 0)
    st.session_state.setdefault("quiz_respuestas", {})
    st.session_state.setdefault("quiz_corregido", False)


def _ir_a_vista(vista: str, modulo_idx: int | None = None, leccion_idx: int | None = None) -> None:
    st.session_state.vista = vista
    if modulo_idx is not None:
        st.session_state.modulo_idx = modulo_idx
    if leccion_idx is not None:
        st.session_state.leccion_idx = leccion_idx
    st.rerun()


def _render_quiz_panel(total_lecciones: int, hechas_total: int) -> None:
    st.markdown('<div class="quiz-float-card">', unsafe_allow_html=True)
    st.markdown('<span class="quiz-badge-draft">En construcción · Sin bloqueo</span>', unsafe_allow_html=True)
    st.markdown("### Cuestionario Compactación")
    st.caption(
        f"Vídeos revisados: {hechas_total}/{total_lecciones} "
        f"(futuro bloqueo: completar los {total_lecciones})."
    )

    q_idx = st.session_state.quiz_idx
    pregunta = CUESTIONARIO_COMPACTACION[q_idx]

    c_prev, c_info, c_next = st.columns([1, 1.4, 1], gap="small")
    with c_prev:
        if st.button("←", key="q_prev", disabled=(q_idx == 0), use_container_width=True):
            st.session_state.quiz_idx = q_idx - 1
            st.rerun()
    with c_info:
        respondidas = len(st.session_state.quiz_respuestas)
        st.markdown(
            f"<div style='text-align:center;font-size:0.82rem;font-weight:700;padding-top:6px;'>{q_idx + 1}/20 · {respondidas} resp.</div>",
            unsafe_allow_html=True,
        )
    with c_next:
        if st.button("→", key="q_next", disabled=(q_idx >= len(CUESTIONARIO_COMPACTACION) - 1), use_container_width=True):
            st.session_state.quiz_idx = q_idx + 1
            st.rerun()

    st.markdown(f"<div class='quiz-q-title'>{pregunta['q']}</div>", unsafe_allow_html=True)

    prev_sel = st.session_state.quiz_respuestas.get(q_idx)
    seleccion = st.radio(
        "Elige una opción:",
        options=list(range(len(pregunta["opts"]))),
        format_func=lambda i: pregunta["opts"][i],
        index=prev_sel if prev_sel is not None else 0,
        key=f"quiz_radio_{q_idx}",
    )
    st.session_state.quiz_respuestas[q_idx] = seleccion

    if st.session_state.quiz_corregido:
        es_ok = seleccion == pregunta["ans"]
        if es_ok:
            st.success(f"Correcta. {pregunta['tip']}")
        else:
            correcta_txt = pregunta["opts"][pregunta["ans"]]
            st.error(f"Incorrecta. Correcta: {correcta_txt} — {pregunta['tip']}")

    st.write("")
    b1, b2 = st.columns(2, gap="small")
    with b1:
        if st.button("Corregir test", key="q_grade", type="primary", use_container_width=True):
            st.session_state.quiz_corregido = True
            st.rerun()
    with b2:
        if st.button("Reiniciar", key="q_reset", use_container_width=True):
            st.session_state.quiz_respuestas = {}
            st.session_state.quiz_corregido = False
            st.session_state.quiz_idx = 0
            st.rerun()

    if st.session_state.quiz_corregido:
        aciertos = sum(
            1
            for i, item in enumerate(CUESTIONARIO_COMPACTACION)
            if st.session_state.quiz_respuestas.get(i) == item["ans"]
        )
        nota = (aciertos / len(CUESTIONARIO_COMPACTACION)) * 10
        st.divider()
        st.markdown(f"**Resultado:** {aciertos}/20 aciertos (**{nota:.1f}/10**)")

    st.markdown("</div>", unsafe_allow_html=True)


_init_state()
_render_header()

vista = st.session_state.vista
modulo_idx = min(max(st.session_state.modulo_idx, 0), len(MODULOS) - 1)
modulo = MODULOS[modulo_idx]
lecciones = modulo["lecciones"]
leccion_idx = min(max(st.session_state.leccion_idx, 0), len(lecciones) - 1)

total_lecciones = sum(len(m["lecciones"]) for m in MODULOS)
hechas_total = len(st.session_state.completadas)

with st.sidebar:
    st.markdown(f"### {TITULO_PORTAL}")
    if st.button("Acceder a la formación", key="sb_inicio", use_container_width=True):
        _ir_a_vista("inicio")
    st.divider()
    for m_i, mod in enumerate(MODULOS):
        if st.button(mod["titulo"], key=f"sb_mod_{m_i}", use_container_width=True):
            _ir_a_vista("modulo", modulo_idx=m_i)
    st.divider()
    for l_i, lec in enumerate(lecciones):
        mark = "✓ " if f"{modulo['id']}:{lec['id']}" in st.session_state.completadas else ""
        if st.button(f"{mark}{lec['titulo']}", key=f"sb_lec_{modulo_idx}_{l_i}", use_container_width=True):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=l_i)

# Barra superior para mostrar/ocultar la ventana flotante del cuestionario
t_col1, t_col2 = st.columns([4.5, 1.5], gap="small", vertical_alignment="center")
with t_col1:
    st.caption(f"Progreso global de vídeos: {hechas_total}/{total_lecciones}")
with t_col2:
    etiqueta_quiz = "Ocultar cuestionario" if st.session_state.quiz_abierto else "Abrir cuestionario"
    if st.button(etiqueta_quiz, key="btn_toggle_quiz", use_container_width=True):
        st.session_state.quiz_abierto = not st.session_state.quiz_abierto
        st.rerun()

if st.session_state.quiz_abierto:
    col_form, col_quiz = st.columns([1.42, 0.92], gap="large")
else:
    col_form = st.container()
    col_quiz = None

with col_form:
    if vista == "inicio":
        st.markdown(
            f"""
            <div class="access-shell">
                <div class="access-top">
                    <div>
                        <div class="portal-eyebrow">Azentis Logística</div>
                        <h2 class="access-heading">Acceder a la formación</h2>
                        <p class="access-desc">Elige una sección operativa para abrir su temario y reproducir los vídeos.</p>
                    </div>
                    <span class="portal-chip">Progreso: {hechas_total}/{total_lecciones}</span>
                </div>
            """,
            unsafe_allow_html=True,
        )

        cols = st.columns(2, gap="medium")
        for idx, mod in enumerate(MODULOS):
            hechas_mod = sum(
                1 for lec in mod["lecciones"] if f"{mod['id']}:{lec['id']}" in st.session_state.completadas
            )
            with cols[idx % 2]:
                st.markdown(
                    f"""
                    <div class="section-card">
                        <div class="section-meta">
                            <span class="section-code">{mod['codigo']}</span>
                            <span class="section-badge">{mod['estado']}</span>
                        </div>
                        <h3 class="section-title">{mod['titulo']}</h3>
                        <p class="section-sub">{mod['subtitulo']}</p>
                        <div style="font-size:0.84rem; color:#334155; font-weight:600; margin-bottom:10px;">
                            {len(mod['lecciones'])} lecciones · {hechas_mod} revisadas
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(
                    f"Abrir {mod['titulo']}",
                    key=f"btn_abrir_{idx}",
                    type="primary",
                    use_container_width=True,
                ):
                    _ir_a_vista("modulo", modulo_idx=idx)

        with cols[len(MODULOS) % 2]:
            st.markdown(
                """
                <div class="section-card locked">
                    <div class="section-meta">
                        <span class="section-code" style="color:#64748b;">MOD-FUTURO</span>
                        <span class="section-badge muted">Próximamente</span>
                    </div>
                    <h3 class="section-title" style="color:#475569;">Nueva sección</h3>
                    <p class="section-sub">Añade más bloques en <code>MODULOS</code> conforme subas nuevos procedimientos.</p>
                    <div style="font-size:0.84rem; color:#64748b; margin-bottom:10px;">Pendiente de publicación</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    elif vista == "modulo":
        c_back, c_prog = st.columns([1.5, 3.5], gap="medium", vertical_alignment="center")
        with c_back:
            if st.button("← Formación", key="btn_back_inicio", use_container_width=True):
                _ir_a_vista("inicio")
        with c_prog:
            hechas_mod = sum(
                1 for lec in lecciones if f"{modulo['id']}:{lec['id']}" in st.session_state.completadas
            )
            st.progress(hechas_mod / max(len(lecciones), 1), text=f"{modulo['titulo']} · {hechas_mod}/{len(lecciones)}")

        st.markdown(
            f"""
            <div class="access-shell" style="margin-top:0.8rem;">
                <div class="access-top">
                    <div>
                        <div class="portal-eyebrow">{modulo['codigo']} · Temario</div>
                        <h2 class="access-heading">{modulo['titulo']}</h2>
                        <p class="access-desc">{modulo['subtitulo']}</p>
                    </div>
                    <span class="portal-chip">{len(lecciones)} lecciones</span>
                </div>
            """,
            unsafe_allow_html=True,
        )

        for l_i, lec in enumerate(lecciones):
            clave = f"{modulo['id']}:{lec['id']}"
            hecho = clave in st.session_state.completadas
            row_cls = "lesson-row done" if hecho else "lesson-row"
            col_row, col_go = st.columns([5.6, 1.4], gap="small", vertical_alignment="center")
            with col_row:
                dur = f" · {lec['duracion']}" if lec["duracion"] else ""
                estado_lbl = "Revisado" if hecho else "Vídeo"
                st.markdown(
                    f"""
                    <div class="{row_cls}">
                        <span class="lesson-title">{lec['titulo']}</span>
                        <span class="lesson-tag">{estado_lbl}{dur}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with col_go:
                if st.button("Ver", key=f"btn_ver_{l_i}", use_container_width=True):
                    _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=l_i)

        st.markdown("</div>", unsafe_allow_html=True)

    elif vista == "leccion":
        leccion = lecciones[leccion_idx]
        clave = f"{modulo['id']}:{leccion['id']}"

        nav1, nav2 = st.columns(2, gap="medium")
        with nav1:
            if st.button(f"← Temario {modulo['titulo']}", key="btn_to_mod", use_container_width=True):
                st.session_state.ultimo_tick.pop(clave, None)
                _ir_a_vista("modulo", modulo_idx=modulo_idx)
        with nav2:
            if st.button("Acceder a la formación", key="btn_to_inicio", use_container_width=True):
                st.session_state.ultimo_tick.pop(clave, None)
                _ir_a_vista("inicio")

        st.markdown(
            f"""
            <div class="access-shell" style="margin-top:0.8rem;">
                <div class="portal-eyebrow">{modulo['titulo']} · Lección {leccion_idx + 1} de {len(lecciones)}</div>
                <h2 class="access-heading" style="margin-bottom:14px;">{leccion['titulo']}</h2>
            """,
            unsafe_allow_html=True,
        )

        _render_video_vimeo(leccion["url"])

        dur_seg = _parsear_duracion_seg(leccion)
        umbral_seg = dur_seg * 0.8 if dur_seg > 0 else 0

        ahora = time.monotonic()
        prev_tick = st.session_state.ultimo_tick.get(clave)
        if prev_tick is not None:
            delta = max(0.0, min(ahora - prev_tick, 3.0))
            st.session_state.tiempo_acumulado[clave] = (
                st.session_state.tiempo_acumulado.get(clave, 0.0) + delta
            )
        st.session_state.ultimo_tick[clave] = ahora

        acumulado = st.session_state.tiempo_acumulado.get(clave, 0.0)
        cumplido_80 = (umbral_seg == 0) or (acumulado >= umbral_seg)

        if cumplido_80 and clave not in st.session_state.completadas:
            st.session_state.completadas.add(clave)
            st.session_state[f"chk_{clave}"] = True

        marcado = st.checkbox(
            "Marcar esta lección como revisada",
            value=(clave in st.session_state.completadas),
            key=f"chk_{clave}",
        )
        if marcado:
            st.session_state.completadas.add(clave)
        else:
            st.session_state.completadas.discard(clave)

        st.write("")
        p_col, n_col = st.columns(2, gap="medium")
        with p_col:
            if st.button("← Anterior", key="btn_prev", disabled=(leccion_idx == 0), use_container_width=True):
                st.session_state.ultimo_tick.pop(clave, None)
                _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx - 1)
        with n_col:
            if st.button(
                "Siguiente →",
                key="btn_next",
                type="primary",
                disabled=(leccion_idx >= len(lecciones) - 1) or (not cumplido_80),
                use_container_width=True,
            ):
                st.session_state.ultimo_tick.pop(clave, None)
                _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx + 1)

        st.markdown("</div>", unsafe_allow_html=True)

        if not cumplido_80 and leccion_idx < len(lecciones) - 1:
            time.sleep(2.5)
            st.rerun()

if col_quiz is not None:
    with col_quiz:
        _render_quiz_panel(total_lecciones, hechas_total)
