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
            max-width: 1120px;
            padding-top: 1.6rem;
            padding-bottom: 4rem;
        }

        [data-testid="stHorizontalBlock"] {
            gap: 1.4rem;
            margin-bottom: 1.1rem;
        }

        .portal-banner {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 22px;
            padding: 22px 28px;
            border-radius: 22px;
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(15, 23, 42, 0.10);
            box-shadow: 0 16px 36px rgba(15, 23, 42, 0.08);
            margin-bottom: 2.1rem;
        }
        .portal-eyebrow {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: #0284c7;
            margin-bottom: 6px;
        }
        .portal-title {
            font-size: clamp(1.35rem, 3.1vw, 2.3rem);
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #0f172a;
            margin: 0;
            line-height: 1.12;
        }
        .portal-chip {
            padding: 8px 14px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            color: #0369a1;
            background: #e0f2fe;
            border: 1px solid #bae6fd;
            white-space: nowrap;
        }

        .access-shell {
            background: rgba(255, 255, 255, 0.86);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(15, 23, 42, 0.10);
            border-radius: 24px;
            padding: 28px;
            box-shadow: 0 18px 42px rgba(15, 23, 42, 0.08);
            margin-bottom: 1.8rem;
        }
        .access-top {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-end;
            justify-content: space-between;
            gap: 14px;
            padding-bottom: 18px;
            margin-bottom: 22px;
            border-bottom: 1px solid rgba(15, 23, 42, 0.10);
        }
        .access-heading {
            font-size: 1.55rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0;
        }
        .access-desc {
            color: #475569;
            font-size: 0.95rem;
            margin: 4px 0 0 0;
        }

        .section-card {
            background: #ffffff;
            border: 1px solid rgba(2, 132, 199, 0.22);
            border-radius: 20px;
            padding: 22px 24px;
            margin-bottom: 1.15rem;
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
            margin-bottom: 10px;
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
            font-size: 1.25rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0 0 6px 0;
        }
        .section-sub {
            font-size: 0.89rem;
            color: #475569;
            margin: 0 0 12px 0;
        }

        .lesson-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 15px;
            padding: 14px 18px;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        }
        .lesson-row.done {
            border-color: #4ade80;
            background: #f0fdf4;
        }
        .lesson-title {
            font-weight: 600;
            color: #0f172a;
            font-size: 0.96rem;
        }
        .lesson-tag {
            font-size: 0.78rem;
            color: #475569;
            white-space: nowrap;
        }

        .player-shell {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 20px;
            padding: 16px;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
            margin-bottom: 1.2rem;
        }

        /* Evitar que el botón se quede en azul claro tras tocar en móvil */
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

        @media (max-width: 680px) {
            .portal-banner {
                flex-direction: column;
                align-items: flex-start;
                padding: 18px;
                margin-bottom: 1.4rem;
            }
            .access-shell {
                padding: 18px 16px;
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
        st.image(str(_logo_file), width=132)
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
    col_logo, col_title, col_chip = st.columns([1.3, 5.5, 2], gap="large", vertical_alignment="center")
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
            f'<div style="text-align:right;"><span class="portal-chip">{len(MODULOS)} sección · {total_lecciones} vídeos</span></div>',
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


def _ir_a_vista(vista: str, modulo_idx: int | None = None, leccion_idx: int | None = None) -> None:
    st.session_state.vista = vista
    if modulo_idx is not None:
        st.session_state.modulo_idx = modulo_idx
    if leccion_idx is not None:
        st.session_state.leccion_idx = leccion_idx
    st.rerun()


_init_state()
_render_header()

vista = st.session_state.vista
modulo_idx = min(max(st.session_state.modulo_idx, 0), len(MODULOS) - 1)
modulo = MODULOS[modulo_idx]
lecciones = modulo["lecciones"]
leccion_idx = min(max(st.session_state.leccion_idx, 0), len(lecciones) - 1)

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

if vista == "inicio":
    total_hechas = len(st.session_state.completadas)
    total_videos = sum(len(m["lecciones"]) for m in MODULOS)

    st.markdown(
        f"""
        <div class="access-shell">
            <div class="access-top">
                <div>
                    <div class="portal-eyebrow">Azentis Logística</div>
                    <h2 class="access-heading">Acceder a la formación</h2>
                    <p class="access-desc">Elige una sección operativa para abrir su temario y reproducir los vídeos.</p>
                </div>
                <span class="portal-chip">Progreso global: {total_hechas}/{total_videos}</span>
            </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2, gap="large")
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
    c_back, c_prog = st.columns([1.4, 3.6], gap="large", vertical_alignment="center")
    with c_back:
        if st.button("← Acceder a la formación", key="btn_back_inicio", use_container_width=True):
            _ir_a_vista("inicio")
    with c_prog:
        hechas_mod = sum(
            1 for lec in lecciones if f"{modulo['id']}:{lec['id']}" in st.session_state.completadas
        )
        st.progress(hechas_mod / max(len(lecciones), 1), text=f"{modulo['titulo']} · {hechas_mod}/{len(lecciones)} completadas")

    st.markdown(
        f"""
        <div class="access-shell" style="margin-top:1.1rem;">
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
        col_row, col_go = st.columns([5.8, 1.4], gap="medium", vertical_alignment="center")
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

    nav1, nav2 = st.columns(2, gap="large")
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
        <div class="access-shell" style="margin-top:1.1rem;">
            <div class="portal-eyebrow">{modulo['titulo']} · Lección {leccion_idx + 1} de {len(lecciones)}</div>
            <h2 class="access-heading" style="margin-bottom:16px;">{leccion['titulo']}</h2>
        """,
        unsafe_allow_html=True,
    )

    _render_video_vimeo(leccion["url"])

    dur_seg = _parsear_duracion_seg(leccion)
    umbral_seg = dur_seg * 0.8 if dur_seg > 0 else 0

    ahora = time.monotonic()
    prev_tick = st.session_state.ultimo_tick.get(clave)
    if prev_tick is not None:
        delta = max(0.0, min(ahora - prev_tick, 10.0))
        st.session_state.tiempo_acumulado[clave] = (
            st.session_state.tiempo_acumulado.get(clave, 0.0) + delta
        )
    st.session_state.ultimo_tick[clave] = ahora

    acumulado = st.session_state.tiempo_acumulado.get(clave, 0.0)
    cumplido_80 = (umbral_seg == 0) or (acumulado >= umbral_seg)

    if cumplido_80 and clave not in st.session_state.completadas:
        st.session_state.completadas.add(clave)
        st.session_state[f"chk_{clave}"] = True

    if umbral_seg > 0:
        pct = min(acumulado / umbral_seg, 1.0)
        st.progress(
            pct,
            text=f"Tiempo en lección: {int(acumulado)}s / objetivo 80% ({int(umbral_seg)}s)",
        )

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
    p_col, n_col = st.columns(2, gap="large")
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
