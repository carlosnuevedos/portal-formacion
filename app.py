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
        "titulo": "COMPACTACIÓN",
        "subtitulo": "Procedimiento primera planta · Systore, PalletLabel y Hoja de control",
        "estado": "Disponible",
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
    # Futuros módulos: copia un bloque como el anterior y añádelo aquí.
]

st.markdown(
    """
    <style>
        .block-container {
            max-width: 980px;
            padding-top: 1.4rem;
            padding-bottom: 3rem;
        }
        .hero-header {
            display: flex;
            align-items: center;
            gap: 18px;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f8fafc;
            padding: 20px 24px;
            border-radius: 16px;
            border: 1px solid rgba(148, 163, 184, 0.25);
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.12);
            margin-bottom: 1.5rem;
        }
        .hero-title {
            font-size: clamp(1.35rem, 3vw, 2.2rem);
            font-weight: 800;
            letter-spacing: 0.02em;
            line-height: 1.15;
            margin: 0;
        }
        .hero-kicker {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #93c5fd;
            font-weight: 700;
            margin-bottom: 4px;
        }
        .access-card {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-left: 6px solid #0284c7;
            border-radius: 14px;
            padding: 22px 24px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
            margin-bottom: 1.25rem;
        }
        .module-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 18px 20px;
            margin-bottom: 1rem;
        }
        .curriculum-box {
            background: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 12px;
            overflow: hidden;
            margin-top: 0.75rem;
            margin-bottom: 1.25rem;
        }
        .curriculum-top {
            background: #f1f5f9;
            border-bottom: 1px solid #cbd5e1;
            padding: 12px 18px;
            font-weight: 700;
            color: #0f172a;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .badge-pill {
            display: inline-block;
            background: #e0f2fe;
            color: #0369a1;
            font-size: 0.78rem;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 999px;
        }
        @media (max-width: 640px) {
            .hero-header {
                flex-direction: column;
                align-items: flex-start;
                padding: 16px;
                gap: 10px;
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
        st.image(str(logo_path), width=140)
    else:
        st.markdown(
            """
            <div style="
                background: rgba(255,255,255,0.08);
                border: 1px dashed rgba(255,255,255,0.35);
                border-radius: 10px;
                padding: 10px 14px;
                font-size: 0.82rem;
                color: #cbd5e1;
            ">
                AZENTIS-SIN-FONDO.png
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_header() -> None:
    col_logo, col_txt = st.columns([1, 4], vertical_alignment="center")
    with col_logo:
        _render_logo()
    with col_txt:
        st.markdown(
            f"""
            <div class="hero-header" style="margin-bottom:0;">
                <div>
                    <div class="hero-kicker">Portal de formación operativa</div>
                    <h1 class="hero-title">{TITULO_PORTAL}</h1>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.write("")


def _render_video_vimeo(url: str) -> None:
    vimeo_id = _extraer_vimeo_id(url)
    if not vimeo_id:
        st.info("Este vídeo aún no tiene enlace configurado.")
        return
    embed_url = f"https://player.vimeo.com/video/{vimeo_id}"
    components.html(
        f'<iframe src="{embed_url}" width="100%" height="315" frameborder="0" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>',
        height=330,
    )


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
    if st.button("🏠 Inicio", key="sb_inicio", use_container_width=True):
        _ir_a_vista("inicio")
    st.divider()
    for m_i, mod in enumerate(MODULOS):
        if st.button(f"📁 {mod['titulo']}", key=f"sb_mod_{m_i}", use_container_width=True):
            _ir_a_vista("modulo", modulo_idx=m_i)
    st.divider()
    st.caption(f"Lecciones en {modulo['titulo']}: {len(lecciones)}")
    for l_i, lec in enumerate(lecciones):
        check = "✅ " if f"{modulo['id']}:{lec['id']}" in st.session_state.completadas else ""
        if st.button(f"{check}{lec['titulo']}", key=f"sb_lec_{m_i}_{l_i}", use_container_width=True):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=l_i)

if vista == "inicio":
    st.markdown(
        """
        <div class="access-card">
            <span class="badge-pill">Acceso principal</span>
            <h2 style="margin:8px 0 6px 0; color:#0f172a;">Acceder a la formación</h2>
            <p style="margin:0; color:#475569;">
                Selecciona un bloque operativo para consultar el temario y reproducir los vídeos paso a paso.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for idx, mod in enumerate(MODULOS):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="module-card">
                    <span class="badge-pill">{mod['estado']}</span>
                    <h3 style="margin:10px 0 6px 0; color:#0f172a;">{mod['titulo']}</h3>
                    <p style="margin:0 0 10px 0; color:#475569; font-size:0.92rem;">{mod['subtitulo']}</p>
                    <div style="font-size:0.85rem; color:#334155; font-weight:600;">
                        {len(mod['lecciones'])} lecciones disponibles
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(
                f"Entrar en {mod['titulo']}",
                key=f"btn_entrar_mod_{idx}",
                type="primary",
                use_container_width=True,
            ):
                _ir_a_vista("modulo", modulo_idx=idx)

    st.markdown(
        """
        <div class="module-card" style="border-style:dashed; background:#ffffff; opacity:0.85;">
            <span class="badge-pill" style="background:#f1f5f9; color:#64748b;">Próximamente</span>
            <h4 style="margin:8px 0 4px 0; color:#334155;">Nuevas secciones operativas</h4>
            <p style="margin:0; color:#64748b; font-size:0.9rem;">
                Añade más bloques en <code>MODULOS</code> conforme vayas publicando contenido.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

elif vista == "modulo":
    nav_left, nav_right = st.columns([1, 3])
    with nav_left:
        if st.button("⬅️ Volver al inicio", key="btn_volver_inicio", use_container_width=True):
            _ir_a_vista("inicio")
    with nav_right:
        completadas_mod = sum(
            1 for lec in lecciones if f"{modulo['id']}:{lec['id']}" in st.session_state.completadas
        )
        st.progress(completadas_mod / max(len(lecciones), 1), text=f"Progreso en {modulo['titulo']}: {completadas_mod}/{len(lecciones)}")

    st.markdown(
        f"""
        <div class="curriculum-box">
            <div class="curriculum-top">
                <span>📚 Temario · {modulo['titulo']}</span>
                <span class="badge-pill">{len(lecciones)} apartados</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    for l_i, lec in enumerate(lecciones):
        clave = f"{modulo['id']}:{lec['id']}"
        hecho = clave in st.session_state.completadas
        c_title, c_meta, c_btn = st.columns([5, 1.5, 1.8], vertical_alignment="center")
        with c_title:
            estado_txt = "✅ " if hecho else "🎬 "
            st.markdown(f"**{estado_txt}{lec['titulo']}**")
        with c_meta:
            st.caption(f"⏱️ {lec['duracion']}" if lec["duracion"] else "Vimeo")
        with c_btn:
            if st.button("Ver vídeo", key=f"btn_ver_{l_i}", use_container_width=True):
                _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=l_i)
        st.divider()

elif vista == "leccion":
    leccion = lecciones[leccion_idx]
    clave = f"{modulo['id']}:{leccion['id']}"

    top_a, top_b = st.columns([1.4, 1.4])
    with top_a:
        if st.button(f"⬅️ Temario {modulo['titulo']}", key="btn_volver_temario", use_container_width=True):
            _ir_a_vista("modulo", modulo_idx=modulo_idx)
    with top_b:
        if st.button("🏠 Inicio", key="btn_leccion_inicio", use_container_width=True):
            _ir_a_vista("inicio")

    st.markdown(f"### {leccion['titulo']}")
    meta_parts = [f"Módulo: **{modulo['titulo']}**", f"Lección {leccion_idx + 1} de {len(lecciones)}"]
    if leccion["duracion"]:
        meta_parts.append(f"Duración estimada: **{leccion['duracion']}**")
    st.caption(" · ".join(meta_parts))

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

    col_prev, col_next = st.columns(2)
    with col_prev:
        if st.button(
            "⬅️ Anterior",
            key="btn_prev_leccion",
            disabled=(leccion_idx == 0),
            use_container_width=True,
        ):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx - 1)

    with col_next:
        if st.button(
            "Siguiente ➡️",
            key="btn_next_leccion",
            disabled=(leccion_idx >= len(lecciones) - 1),
            use_container_width=True,
        ):
            _ir_a_vista("leccion", modulo_idx=modulo_idx, leccion_idx=leccion_idx + 1)
