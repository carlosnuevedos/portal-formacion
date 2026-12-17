from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

TITULO_PORTAL = "FORMACIÓN PERSAN SILO 1ª PLANTA"
LOGO_FILENAME = "AZENTIS-SIN-FONDO.png"

st.set_page_config(
    page_title=TITULO_PORTAL,
    page_icon="🎓",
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
            {"id": "1.1", "titulo": "1.1 Acceder a compartimentos", "duracion": "", "tipo": "vimeo", "url": "1256325719"},
            {"id": "1.2", "titulo": "1.2 Aplicar filtros", "duracion": "", "tipo": "vimeo", "url": "1256325707"},
            {"id": "1.3", "titulo": "1.3 Pedir pallets a la bahía 1149", "duracion": "", "tipo": "vimeo", "url": "1256325709"},
            {"id": "1.4", "titulo": "1.4 Revisar lo que viene a la bahía 1149", "duracion": "", "tipo": "vimeo", "url": "1256325700"},
            {"id": "1.5", "titulo": "1.5 Pasillo 1104", "duracion": "", "tipo": "vimeo", "url": "1256325708"},
            {"id": "1.6", "titulo": "1.6 Modificar pallets compactados y etiquetas", "duracion": "", "tipo": "vimeo", "url": "1256325689"},
            {"id": "1.7", "titulo": "1.7 Rechazo", "duracion": "", "tipo": "vimeo", "url": "1256325688"},
            {"id": "1.8", "titulo": "1.8 Hoja Control de compactación", "duracion": "", "tipo": "vimeo", "url": "1256325690"},
            {"id": "1.9", "titulo": "1.9 Resumen Visión Global", "duracion": "", "tipo": "vimeo", "url": "1256325687"},
        ],
    },
    # Añade aquí futuras secciones con la misma estructura.
]

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at 12% 8%, rgba(14, 165, 233, 0.16), transparent 36%),
                radial-gradient(circle at 88% 18%, rgba(56, 189, 248, 0.10), transparent 32%),
                linear-gradient(180deg, #070b14 0%, #0b1220 55%, #070b14 100%);
            color: #e2e8f0;
        }

        .block-container {
            max-width: 1080px;
            padding-top: 1.4rem;
            padding-bottom: 3.5rem;
        }

        /* Cabecera moderna */
        .portal-banner {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            padding: 20px 26px;
            border-radius: 20px;
            background: rgba(15, 23, 42, 0.78);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.18);
            box-shadow: 0 20px 45px rgba(0, 0, 0, 0.42);
            margin-bottom: 1.6rem;
        }
        .portal-eyebrow {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: #38bdf8;
            margin-bottom: 6px;
        }
        .portal-title {
            font-size: clamp(1.35rem, 3.2vw, 2.35rem);
            font-weight: 800;
            letter-spacing: -0.02em;
            color: #f8fafc;
            margin: 0;
            line-height: 1.1;
        }
        .portal-chip {
            padding: 7px 12px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 600;
            color: #bae6fd;
            background: rgba(2, 132, 199, 0.18);
            border: 1px solid rgba(56, 189, 248, 0.35);
            white-space: nowrap;
        }

        /* Ventana principal "Acceder a la formación" */
        .access-shell {
            background: rgba(15, 23, 42, 0.72);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 24px;
            padding: 26px;
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
        }
        .access-top {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-end;
            justify-content: space-between;
            gap: 12px;
            padding-bottom: 18px;
            margin-bottom: 20px;
            border-bottom: 1px solid rgba(148, 163, 184, 0.16);
        }
        .access-heading {
            font-size: 1.5rem;
            font-weight: 800;
            color: #f8fafc;
            margin: 0;
        }
        .access-desc {
            color: #94a3b8;
            font-size: 0.94rem;
            margin: 4px 0 0 0;
        }

        /* Tarjetas de sección dentro de Acceder a la formación */
        .section-card {
            position: relative;
            background: linear-gradient(160deg, rgba(30, 41, 59, 0.72) 0%, rgba(15, 23, 42, 0.92) 100%);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-radius: 18px;
            padding: 20px 22px;
            margin-bottom: 12px;
            transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
        }
        .section-card:hover {
            transform: translateY(-2px);
            border-color: rgba(56, 189, 248, 0.65);
            box-shadow: 0 14px 32px rgba(2, 132, 199, 0.18);
        }
        .section-card.locked {
            background: rgba(15, 23, 42, 0.45);
            border: 1px dashed rgba(148, 163, 184, 0.25);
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
            font-weight: 700;
            letter-spacing: 0.1em;
            color: #38bdf8;
        }
        .section-badge {
            font-size: 0.72rem;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.16);
            color: #6ee7b7;
            border: 1px solid rgba(16, 185, 129, 0.35);
        }
        .section-badge.muted {
            background: rgba(148, 163, 184, 0.14);
            color: #94a3b8;
            border-color: rgba(148, 163, 184, 0.25);
        }
        .section-title {
            font-size: 1.25rem;
            font-weight: 800;
            color: #f8fafc;
            margin: 0 0 6px 0;
        }
        .section-sub {
            font-size: 0.88rem;
            color: #94a3b8;
            margin: 0 0 14px 0;
        }

        /* Filas de temario tipo curriculum moderno */
        .lesson-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            background: rgba(15, 23, 42, 0.78);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 14px;
            padding: 13px 16px;
            margin-bottom: 8px;
        }
        .lesson-row.done {
            border-color: rgba(16, 185, 129, 0.35);
            background: rgba(6, 78, 59, 0.22);
        }
        .lesson-title {
            font-weight: 600;
            color: #f1f5f9;
            font-size: 0.96rem;
        }
        .lesson-tag {
            font-size: 0.76rem;
            color: #94a3b8;
            white-space: nowrap;
        }

        /* Reproductor */
        .player-shell {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 20px;
            padding: 14px;
            box-shadow: 0 20px 45px rgba(0, 0, 0, 0.45);
        }

        /* Botones */
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            border: 1px solid rgba(148, 163, 184, 0.26) !important;
            background: rgba(30, 41, 59, 0.85) !important;
            color: #f8fafc !important;
            transition: all 0.16s ease !important;
        }
        .stButton > button:hover:not(:disabled) {
            border-color: #38bdf8 !important;
            background: rgba(2, 132, 199, 0.28) !important;
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #0284c7 0%, #0ea5e9 100%) !important;
            border: none !important;
            color: #ffffff !important;
            box-shadow: 0 8px 20px rgba(14, 165, 233, 0.28) !important;
        }

        @media (max-width: 680px) {
            .portal-banner {
                flex-direction: column;
                align-items: flex-start;
                padding: 16px 18px;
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


def _render_logo() -> None:
    logo_path = Path(LOGO_FILENAME)
    if logo_path.exists():
        st.image(str(logo_path), width=128)
    else:
        st.markdown(
            """
            <div style="
                padding: 10px 14px;
                border-radius: 12px;
                border: 1px dashed rgba(148,163,184,0.4);
                color: #94a3b8;
                font-size: 0.78rem;
            ">
                AZENTIS-SIN-FONDO.png
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_header() -> None:
    st.markdown('<div class="portal-banner">', unsafe_allow_html=True)
    col_logo, col_title, col_chip = st.columns([1.3, 5.5, 2], vertical_alignment="center")
    with col_logo:
        _render_logo()
    with col_title:
        st.markdown(
            f"""
            <div class="portal-eyebrow">Azentis · Centro de entrenamiento</div>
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
    st.session_state.setdefault("vista", "inicio")  # inicio | modulo | leccion
    st.session_state.setdefault("modulo_idx", 0)
    st.session_state.setdefault("leccion_idx", 0)
    st.session_state.setdefault("completadas", set())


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
                    <div class="portal-eyebrow">Portal de acceso</div>
                    <h2 class="access-heading">Acceder a la formación</h2>
                    <p class="access-desc">Elige una sección operativa para abrir su temario y reproducir los vídeos.</p>
                </div>
                <span class="portal-chip">Progreso global: {total_hechas}/{total_videos}</span>
            </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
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
                    <div style="font-size:0.82rem; color:#cbd5e1; margin-bottom:10px;">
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
                <h3 class="section-title" style="color:#94a3b8;">Nueva sección</h3>
                <p class="section-sub">Añade más bloques en <code>MODULOS</code> conforme subas nuevos procedimientos.</p>
                <div style="font-size:0.82rem; color:#64748b; margin-bottom:10px;">Pendiente de publicación</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)

elif vista == "modulo":
    c_back, c_prog = st.columns([1.4, 3.6], vertical_alignment="center")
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
        col_row, col_go = st.columns([5.8, 1.4], vertical_alignment="center")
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

    nav1, nav2 = st.columns(2)
    with nav1:
        if st.button(f"← Temario {modulo['titulo']}", key="btn_to_mod", use_container_width=True):
            _ir_a_vista("modulo", modulo_idx=modulo_idx)
    with nav2:
        if st.button("Acceder a la formación", key="btn_to_inicio", use_container_width=True):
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

    st.write("")
    marcado = st.checkbox(
        "Marcar esta lección como revisada",
        value=(clave in st.session_state.completadas),
        key=f"chk_{clave}",
    )
    if marcado:
        st.session_state.completadas.add(clave)
    else:
        st.session_state.completadas.discard(clave)

    p_col, n_col = st.columns(2)
    with p_col:
        if st.button("← Anterior", key="btn_prev", disabled=(leccion_idx == 0), use_container_width=True):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx - 1)
    with n_col:
        if st.button(
            "Siguiente →",
            key="btn_next",
            type="primary",
            disabled=(leccion_idx >= len(lecciones) - 1),
            use_container_width=True,
        ):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx + 1)

    st.markdown("</div>", unsafe_allow_html=True)
