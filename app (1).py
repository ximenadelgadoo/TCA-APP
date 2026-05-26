import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(
    page_title="TCA en Hombres – UTCA Zambrano Hellion",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════════════════
# CSS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800;900&family=Sora:wght@400;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.stApp {
    background: #F0F6FF;
    min-height: 100vh;
}

/* ── HERO ── */
.hero-wrap {
    position: relative;
    border-radius: 24px;
    overflow: hidden;
    margin-bottom: 2.5rem;
    min-height: 420px;
    display: flex;
    align-items: center;
}
.hero-img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center top;
    filter: brightness(0.38);
}
.hero-overlay {
    position: relative;
    z-index: 2;
    padding: 4rem 3rem;
    width: 100%;
}
.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.35);
    color: #B3D9F7;
    border-radius: 50px;
    padding: 5px 18px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}
.hero-title {
    font-family: 'Sora', sans-serif;
    font-size: 3rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.15;
    margin: 0 0 1rem 0;
    max-width: 700px;
}
.hero-title span { color: #64B5F6; }
.hero-sub {
    font-size: 1.1rem;
    color: #B0BEC5;
    max-width: 560px;
    line-height: 1.7;
    margin: 0;
}
.hero-pills {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 1.8rem;
}
.hero-pill {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    color: #E3F2FD;
    border-radius: 50px;
    padding: 6px 16px;
    font-size: 0.85rem;
    font-weight: 600;
}

/* ── SECCIÓN ── */
.sec-label {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #1976D2;
    margin-bottom: 6px;
}
.sec-title {
    font-family: 'Sora', sans-serif;
    font-size: 1.9rem;
    font-weight: 800;
    color: #0D2137;
    margin: 0 0 0.6rem 0;
    line-height: 1.2;
}
.sec-title span { color: #1565C0; }
.sec-intro {
    font-size: 1.02rem;
    color: #455A64;
    line-height: 1.75;
    max-width: 760px;
    margin-bottom: 1.5rem;
}

/* ── IMAGEN CON CAPTION ── */
.img-card {
    border-radius: 16px;
    overflow: hidden;
    position: relative;
    box-shadow: 0 4px 24px rgba(13,71,161,0.12);
}
.img-card img {
    width: 100%;
    height: 220px;
    object-fit: cover;
    display: block;
}
.img-caption {
    background: linear-gradient(0deg, rgba(13,36,80,0.9) 0%, transparent 100%);
    position: absolute;
    bottom: 0; left: 0; right: 0;
    padding: 1.2rem 1rem 0.9rem 1rem;
    color: #fff;
    font-size: 0.88rem;
    font-weight: 600;
    line-height: 1.4;
}

/* ── STAT CARDS ── */
.stat-card {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 1.5rem 1.2rem;
    text-align: center;
    box-shadow: 0 2px 16px rgba(21,101,192,0.08);
    border-top: 4px solid #1976D2;
    height: 100%;
}
.stat-num {
    font-family: 'Sora', sans-serif;
    font-size: 2.5rem;
    font-weight: 800;
    color: #0D47A1;
}
.stat-label {
    font-size: 0.87rem;
    color: #546E7A;
    margin-top: 5px;
    line-height: 1.45;
}

/* ── RED FLAG CARDS ── */
.rf-card {
    background: #FFFFFF;
    border-radius: 14px;
    padding: 1.2rem 1.3rem;
    margin-bottom: 0.9rem;
    border-left: 5px solid #1565C0;
    box-shadow: 0 2px 10px rgba(21,101,192,0.08);
}
.rf-title {
    font-weight: 700;
    font-size: 1rem;
    color: #0D47A1;
    margin-bottom: 4px;
}
.rf-desc {
    font-size: 0.93rem;
    color: #37474F;
    line-height: 1.6;
}
.rf-card.conductual { border-left-color: #D32F2F; }
.rf-card.emocional  { border-left-color: #7B1FA2; }
.rf-card.social     { border-left-color: #2E7D32; }

/* ── QUIZZ SECTION ── */
.quiz-banner {
    background: linear-gradient(135deg, #0A2342 0%, #1565C0 60%, #1976D2 100%);
    border-radius: 20px;
    padding: 2.8rem 2.5rem;
    color: white;
    margin: 1.5rem 0;
    box-shadow: 0 6px 28px rgba(13,71,161,0.3);
    position: relative;
    overflow: hidden;
}
.quiz-banner::after {
    content: '?';
    position: absolute;
    right: 40px; top: 50%;
    transform: translateY(-50%);
    font-size: 10rem;
    font-weight: 900;
    color: rgba(255,255,255,0.05);
    font-family: 'Sora', sans-serif;
    line-height: 1;
}
.quiz-title {
    font-family: 'Sora', sans-serif;
    font-size: 1.75rem;
    font-weight: 800;
    margin-bottom: 0.5rem;
}
.quiz-sub {
    color: #90CAF9;
    font-size: 1rem;
    line-height: 1.6;
    max-width: 580px;
    margin-bottom: 1.6rem;
}
.quiz-card {
    background: #FFFFFF;
    border-radius: 14px;
    padding: 1.4rem 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 0 2px 14px rgba(21,101,192,0.10);
    border-top: 4px solid #1976D2;
    display: flex;
    flex-direction: column;
    gap: 10px;
}
.quiz-card-title {
    font-family: 'Sora', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #0D47A1;
}
.quiz-card-desc {
    font-size: 0.91rem;
    color: #546E7A;
    line-height: 1.55;
}
.quiz-btn {
    display: inline-block;
    background: linear-gradient(135deg, #1565C0, #1976D2);
    color: #FFFFFF !important;
    text-decoration: none !important;
    border-radius: 8px;
    padding: 9px 22px;
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 0.3px;
    align-self: flex-start;
    box-shadow: 0 3px 12px rgba(21,101,192,0.3);
    transition: opacity 0.2s;
}
.quiz-btn:hover { opacity: 0.88; }
.quiz-pending {
    display: inline-block;
    background: #E3F2FD;
    color: #1565C0 !important;
    text-decoration: none !important;
    border-radius: 8px;
    padding: 9px 22px;
    font-size: 0.9rem;
    font-weight: 700;
    border: 2px dashed #90CAF9;
    align-self: flex-start;
}

/* ── UTCA BANNER ── */
.utca-wrap {
    background: linear-gradient(135deg, #0D47A1 0%, #1976D2 100%);
    border-radius: 20px;
    padding: 2.8rem 2.5rem;
    color: white;
    margin: 2rem 0;
    box-shadow: 0 6px 28px rgba(13,71,161,0.28);
}
.utca-title {
    font-family: 'Sora', sans-serif;
    font-size: 1.8rem;
    font-weight: 800;
    margin-bottom: 0.4rem;
}
.utca-sub {
    color: #90CAF9;
    font-size: 1rem;
    margin-bottom: 1.5rem;
}
.utca-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 1rem;
}
.utca-item {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 10px;
    padding: 0.8rem 1rem;
    font-size: 0.93rem;
    color: #E3F2FD;
}

/* ── BOXES ── */
.info-box {
    background: #E3F2FD;
    border: 1.5px solid #90CAF9;
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    font-size: 0.97rem;
    color: #0D2137;
    line-height: 1.7;
    margin: 1rem 0;
}
.warn-box {
    background: #FFF8E1;
    border: 1.5px solid #FFD54F;
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    font-size: 0.97rem;
    color: #37270A;
    line-height: 1.7;
    margin: 1rem 0;
}
.alert-box {
    background: #FFEBEE;
    border: 1.5px solid #EF9A9A;
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    font-size: 0.97rem;
    color: #4A0B0B;
    line-height: 1.7;
    margin: 1rem 0;
}

/* ── TESTIMONIOS ── */
.test-card {
    background: #fff;
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    border-top: 4px solid #1976D2;
    box-shadow: 0 2px 10px rgba(21,101,192,0.08);
}
.test-comillas {
    font-size: 3rem;
    color: #BBDEFB;
    font-family: Georgia, serif;
    line-height: 0.8;
    display: block;
    margin-bottom: 6px;
}
.test-texto {
    font-size: 0.97rem;
    color: #263238;
    line-height: 1.7;
    font-style: italic;
}
.test-nombre {
    font-weight: 700;
    color: #0D47A1;
    font-size: 0.97rem;
    margin-top: 10px;
}
.test-meta {
    font-size: 0.8rem;
    color: #78909C;
}

/* ── TIPO TCA CARDS ── */
.tipo-card {
    background: #fff;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 2px 14px rgba(21,101,192,0.10);
    height: 100%;
}
.tipo-img {
    width: 100%;
    height: 160px;
    object-fit: cover;
    display: block;
}
.tipo-body {
    padding: 1.1rem 1.2rem;
}
.tipo-nombre {
    font-family: 'Sora', sans-serif;
    font-weight: 700;
    font-size: 1.02rem;
    color: #0D47A1;
    margin-bottom: 5px;
}
.tipo-desc {
    font-size: 0.91rem;
    color: #546E7A;
    line-height: 1.6;
}

/* ── DIVIDER ── */
.divider {
    height: 2px;
    background: linear-gradient(90deg, transparent, #90CAF9, transparent);
    border: none;
    margin: 2.5rem 0;
}

/* ── FORM ── */
.form-wrap {
    background: #fff;
    border-radius: 16px;
    padding: 2rem;
    box-shadow: 0 2px 16px rgba(21,101,192,0.09);
    margin-top: 1rem;
}

/* ── FOOTER ── */
.footer {
    text-align: center;
    padding: 2rem 1rem;
    font-size: 0.84rem;
    color: #78909C;
    border-top: 1px solid #BBDEFB;
    margin-top: 3rem;
}

/* Streamlit overrides */
div[data-testid="stTextArea"] textarea {
    border: 1.5px solid #90CAF9 !important;
    border-radius: 10px !important;
}
div[data-testid="stTextInput"] input {
    border: 1.5px solid #90CAF9 !important;
    border-radius: 10px !important;
}
div.stButton > button {
    background: linear-gradient(135deg, #1565C0, #1976D2) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.8rem !important;
    font-size: 0.97rem !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 14px rgba(21,101,192,0.28) !important;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TESTIMONIOS helpers
# ══════════════════════════════════════════════════════════════════════════════
TESTIMONIOS_FILE = "testimonios.json"

def cargar_testimonios():
    if os.path.exists(TESTIMONIOS_FILE):
        with open(TESTIMONIOS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_testimonios(t):
    with open(TESTIMONIOS_FILE, "w", encoding="utf-8") as f:
        json.dump(t, f, ensure_ascii=False, indent=2)


# ══════════════════════════════════════════════════════════════════════════════
# DATOS
# ══════════════════════════════════════════════════════════════════════════════

# ── Cuestionarios — AGREGA TUS LINKS AQUÍ ────────────────────────────────────
CUESTIONARIOS = [
    {
        "titulo": "Cuestionario de Dismorfia Corporal (BDD-Q)",
        "desc": "Detecta preocupaciones excesivas sobre la apariencia física. Responde con honestidad — no hay respuestas correctas ni incorrectas.",
        "tiempo": "~8 min",
        "link": "PENDIENTE",  # 👈 Sustituye con tu link de Google Forms
        "icono": "🪞",
    },
    {
        "titulo": "Escala de Actitudes ante la Alimentación (EAT-26)",
        "desc": "Evalúa conductas y actitudes relacionadas con la alimentación que pueden indicar riesgo de desarrollar un TCA.",
        "tiempo": "~5 min",
        "link": "PENDIENTE",  # 👈 Sustituye con tu link de Google Forms
        "icono": "🍽️",
    },
    {
        "titulo": "Cuestionario de Imagen Corporal Masculina",
        "desc": "Específico para hombres — explora la relación con el cuerpo, el músculo y la presión social del ideal físico masculino.",
        "tiempo": "~6 min",
        "link": "PENDIENTE",  # 👈 Sustituye con tu link de Google Forms
        "icono": "💪",
    },
]

# ── Red flags ─────────────────────────────────────────────────────────────────
RED_FLAGS = {
    "Conductuales": {
        "clase": "conductual",
        "items": [
            ("🏋️", "Ejercicio compulsivo", "Entrenar aunque haya lesión, enfermedad o agotamiento extremo. Sentir culpa o angustia intensa si no se puede hacer ejercicio un día."),
            ("📊", "Contar macros de forma obsesiva", "Calcular proteínas, carbohidratos y calorías de cada comida de manera que interfiere con la vida diaria y genera ansiedad."),
            ("🚫", "Eliminar grupos de alimentos", "Quitar carbohidratos, grasas o azúcares por completo sin indicación médica, bajo la creencia de que hacerlo mejorará el cuerpo."),
            ("💊", "Uso de suplementos o sustancias", "Consumir quemadores de grasa, diuréticos, laxantes o esteroides de forma no supervisada para cambiar la composición corporal."),
            ("🪣", "Purgas o compensaciones", "Vomitar, usar laxantes o hacer ejercicio excesivo para 'compensar' lo comido después de un atracón."),
            ("🍽️", "Rituales rígidos con la comida", "Comer siempre las mismas cantidades, en el mismo orden, en los mismos horarios; angustiarse si algo cambia."),
        ],
    },
    "Físicos": {
        "clase": "fisico",
        "items": [
            ("📉", "Cambio drástico de peso o masa", "Perder o ganar peso/músculo de forma acelerada. Fluctuaciones mayores al 10% del peso corporal en pocas semanas son señal de alerta."),
            ("😵", "Mareos, debilidad y fatiga", "Sensación de debilidad general, dificultad para concentrarse, mareos al levantarse o al finalizar el entrenamiento."),
            ("🌡️", "Intolerancia al frío constante", "Sentir frío extremo incluso en ambientes cálidos; el cuerpo pierde la capacidad de regular la temperatura por falta de energía."),
            ("💓", "Palpitaciones y ritmo irregular", "Latidos rápidos, lentos o irregulares en reposo. Los desequilibrios de electrolitos por TCA afectan directamente al corazón."),
            ("💪", "Obsesión por no tener suficiente músculo", "Verse 'pequeño' o 'delgado' aunque el tamaño muscular sea normal o grande — señal clásica de vigorexia o dismorfia muscular."),
            ("💤", "Alteraciones del sueño y energía", "Insomnio, fatiga crónica o necesidad extrema de dormir relacionados con la alimentación restrictiva o los atracones nocturnos."),
        ],
    },
    "Emocionales": {
        "clase": "emocional",
        "items": [
            ("🪞", "Verse distorsionado en el espejo", "Percibir el propio cuerpo como defectuoso, pequeño o gordo de manera que no coincide con la realidad — distorsión de la imagen corporal."),
            ("😤", "Irritabilidad y cambios de humor", "La restricción calórica y la desnutrición afectan directamente el estado de ánimo y la regulación emocional."),
            ("😰", "Ansiedad extrema ante la comida", "Angustia o ataques de pánico al comer en público, al no poder controlar los alimentos, o al salir de la rutina alimentaria."),
            ("🧠", "Pensamientos intrusivos sobre el cuerpo", "La mente regresa constantemente a pensamientos sobre el peso, los músculos, las calorías o los 'defectos' físicos percibidos."),
            ("😔", "Autoestima ligada al físico", "Sentir que el valor como persona depende completamente de cómo se ve el cuerpo, el peso o el nivel de definición muscular."),
        ],
    },
    "Sociales": {
        "clase": "social",
        "items": [
            ("🏠", "Evitar comidas sociales", "Rechazar reuniones, salidas o eventos familiares por no poder controlar qué se come o por vergüenza al comer frente a otros."),
            ("📱", "Compararse con 'influencers de fitness'", "Dedicar horas a comparar el propio cuerpo con cuerpos digitalmente alterados en redes sociales, generando insatisfacción crónica."),
            ("🤐", "Negar o minimizar el problema", "Decir 'estoy bien', 'solo cuido mi alimentación' o 'es disciplina, no un problema' cuando el comportamiento ya afecta la vida diaria."),
            ("🏋️", "Aislarse por el gimnasio", "Priorizar el entrenamiento sobre el trabajo, los estudios o las relaciones personales; sentir que nada importa más que entrenar."),
        ],
    },
}

TIPOS_TCA = [
    {
        "nombre": "Anorexia Nerviosa",
        "icono": "⚖️",
        "img": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&q=80",
        "desc": "Restricción severa de alimentos, miedo intenso a subir de peso y percepción distorsionada del cuerpo. En hombres suele presentarse con búsqueda de 'estar tonificado' más que delgado.",
    },
    {
        "nombre": "Dismorfia Muscular (Vigorexia)",
        "icono": "💪",
        "img": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400&q=80",
        "desc": "Preocupación obsesiva por no tener suficiente músculo. El hombre se ve 'pequeño' aunque sea musculoso. Lleva a ejercicio compulsivo, uso de suplementos y aislamiento social.",
    },
    {
        "nombre": "Bulimia Nerviosa",
        "icono": "🔄",
        "img": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=400&q=80",
        "desc": "Episodios de atracones seguidos de compensaciones (vómito, laxantes, ejercicio excesivo). En hombres con frecuencia pasa desapercibida por el estigma de buscar ayuda.",
    },
    {
        "nombre": "Trastorno por Atracón",
        "icono": "🍽️",
        "img": "https://images.unsplash.com/photo-1547592180-85f173990554?w=400&q=80",
        "desc": "Episodios de comer grandes cantidades sin control, seguidos de culpa y malestar intenso, pero sin conductas de compensación. Es el TCA más común en hombres.",
    },
]

STATS = [
    ("1 de 3", "personas con TCA es hombre — pero solo 1 de 10 busca ayuda"),
    ("40%", "de los hombres con TCA presentan vigorexia o dismorfia muscular"),
    ("6 años", "es el tiempo promedio que tarda un hombre en recibir diagnóstico"),
    ("2ª causa", "de muerte entre enfermedades psiquiátricas en jóvenes"),
]


# ══════════════════════════════════════════════════════════════════════════════
# PÁGINA
# ══════════════════════════════════════════════════════════════════════════════

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <img class="hero-img"
         src="https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=1400&q=80"
         alt="Hombre en el gimnasio">
    <div class="hero-overlay">
        <div class="hero-tag">🏥 UTCA · Hospital Zambrano Hellion · Tec Salud</div>
        <h1 class="hero-title">
            Los hombres también<br>
            <span>sufren TCA.</span><br>
            Y también merecen ayuda.
        </h1>
        <p class="hero-sub">
            Los Trastornos de la Conducta Alimentaria afectan a millones de hombres —
            pero el estigma los silencia. Aprende a reconocer las señales antes de que sea demasiado tarde.
        </p>
        <div class="hero-pills">
            <span class="hero-pill">🚩 Red Flags</span>
            <span class="hero-pill">🪞 Dismorfia Corporal</span>
            <span class="hero-pill">📋 Cuestionarios de detección</span>
            <span class="hero-pill">🏥 UTCA Zambrano Hellion</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── STATS ─────────────────────────────────────────────────────────────────────
cols = st.columns(4)
for col, (num, label) in zip(cols, STATS):
    with col:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-num">{num}</div>
            <div class="stat-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── QUÉ SON ───────────────────────────────────────────────────────────────────
col_txt, col_img = st.columns([3, 2])
with col_txt:
    st.markdown("""
    <div class="sec-label">📖 Información clave</div>
    <h2 class="sec-title">¿Qué son los <span>Trastornos de la Conducta Alimentaria</span>?</h2>
    <p class="sec-intro">
    Los TCA son enfermedades mentales graves — no caprichos, no fases, no falta de fuerza de voluntad.
    Afectan la relación de una persona con la comida, su cuerpo y su identidad, alterando el funcionamiento
    del corazón, los huesos, el sistema hormonal y la mente.
    <br><br>
    En hombres, los TCA frecuentemente se disfrazan de <strong>"disciplina"</strong>, <strong>"estilo de vida fitness"</strong>
    o <strong>"hábitos saludables"</strong>, lo que retrasa el diagnóstico por años.
    </p>
    <div class="warn-box">
    ⚠️ <strong>El estigma mata.</strong> Los hombres con TCA tienen menos probabilidad de ser diagnosticados
    y mayor riesgo de complicaciones graves, precisamente porque no se habla del tema.
    </div>
    """, unsafe_allow_html=True)
with col_img:
    st.markdown("""
    <div class="img-card" style="margin-top:2.5rem;">
        <img src="https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=600&q=80"
             alt="Consulta médica">
        <div class="img-caption">La detección temprana cambia el pronóstico</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── TIPOS ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-label">🔍 Conoce los tipos</div>
<h2 class="sec-title">TCA más frecuentes <span>en hombres</span></h2>
<p class="sec-intro">No todos los TCA se ven igual. En hombres, la vigorexia y el trastorno por atracón son los más comunes — y los más ignorados.</p>
""", unsafe_allow_html=True)

cols = st.columns(4)
for col, tipo in zip(cols, TIPOS_TCA):
    with col:
        st.markdown(f"""
        <div class="tipo-card">
            <img class="tipo-img" src="{tipo['img']}" alt="{tipo['nombre']}">
            <div class="tipo-body">
                <div class="tipo-nombre">{tipo['icono']} {tipo['nombre']}</div>
                <div class="tipo-desc">{tipo['desc']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── RED FLAGS ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-label">🚩 Señales de alerta</div>
<h2 class="sec-title">¿Reconoces estas <span>señales en ti</span> o en alguien cercano?</h2>
<p class="sec-intro">
Estas conductas, síntomas o emociones no siempre significan un TCA — pero sí indican que es momento de hablar con un profesional.
<strong>No esperes a que empeore.</strong>
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div class="alert-box">
🔴 <strong>Si identificas 3 o más señales</strong> en ti mismo o en alguien cercano, te recomendamos responder
los cuestionarios de detección más abajo y consultar a la UTCA del Hospital Zambrano Hellion.
</div>
""", unsafe_allow_html=True)

for categoria, datos in RED_FLAGS.items():
    with st.expander(f"{'🔴' if categoria=='Conductuales' else '🔵' if categoria=='Físicos' else '🟣' if categoria=='Emocionales' else '🟢'} {categoria} — {len(datos['items'])} señales", expanded=True):
        col1, col2 = st.columns(2)
        for i, (icono, titulo, desc) in enumerate(datos["items"]):
            with (col1 if i % 2 == 0 else col2):
                st.markdown(f"""
                <div class="rf-card {datos['clase']}">
                    <div class="rf-title">{icono} {titulo}</div>
                    <div class="rf-desc">{desc}</div>
                </div>
                """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── CUESTIONARIOS ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="quiz-banner">
    <div class="quiz-title">📋 ¿Podrías estar en riesgo?</div>
    <p class="quiz-sub">
        Nuestro equipo ha desarrollado cuestionarios validados para detectar conductas de riesgo relacionadas
        con la dismorfia corporal y los TCA en hombres. Son anónimos, gratuitos y toman menos de 10 minutos.
        Los resultados te orientarán sobre si debes buscar una evaluación profesional.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="sec-label" style="margin-top:1.5rem;">📝 Cuestionarios disponibles</div>
<p class="sec-intro" style="margin-bottom:1rem;">Selecciona el cuestionario que quieras responder. Si tienes dudas sobre cuál elegir, te recomendamos comenzar con el primero.</p>
""", unsafe_allow_html=True)

for q in CUESTIONARIOS:
    if q["link"] == "PENDIENTE":
        btn_html = f'<span class="quiz-pending">🔒 Próximamente disponible</span>'
    else:
        btn_html = f'<a class="quiz-btn" href="{q["link"]}" target="_blank">Responder cuestionario →</a>'

    st.markdown(f"""
    <div class="quiz-card">
        <div class="quiz-card-title">{q['icono']} {q['titulo']} &nbsp;
            <span style="font-size:0.78rem; font-weight:500; color:#90A4AE; background:#F1F8FE;
                         padding:2px 10px; border-radius:20px;">⏱ {q['tiempo']}</span>
        </div>
        <div class="quiz-card-desc">{q['desc']}</div>
        {btn_html}
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="info-box">
ℹ️ <strong>¿Cómo usar los resultados?</strong> Los cuestionarios son herramientas de detección, no diagnósticos.
Si obtienes una puntuación de riesgo, te recomendamos compartir el resultado con un profesional de salud
o acudir directamente a la UTCA del Hospital Zambrano Hellion para una evaluación completa y sin costo de orientación inicial.
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── IMÁGENES INFORMATIVAS ──────────────────────────────────────────────────────
st.markdown("""
<div class="sec-label">📸 El TCA en contexto</div>
<h2 class="sec-title">Lo que <span>nadie habla</span> en el gym</h2>
<p class="sec-intro">La cultura del fitness puede ser un factor de riesgo cuando la búsqueda del cuerpo "ideal" se convierte en una obsesión que afecta la salud.</p>
""", unsafe_allow_html=True)

im1, im2, im3 = st.columns(3)
imagenes = [
    ("https://images.unsplash.com/photo-1594381898411-846e7d193883?w=500&q=80",
     "La dismorfia muscular afecta al 22% de hombres en gimnasios"),
    ("https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=500&q=80",
     "Los médicos raramente preguntan a hombres sobre conductas alimentarias"),
    ("https://images.unsplash.com/photo-1551076805-e1869033e561?w=500&q=80",
     "El tratamiento multidisciplinario es efectivo y la recuperación es posible"),
]
for col, (url, caption) in zip([im1, im2, im3], imagenes):
    with col:
        st.markdown(f"""
        <div class="img-card">
            <img src="{url}" alt="{caption}">
            <div class="img-caption">{caption}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── CÓMO HABLAR ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-label">💬 Guía para el entorno</div>
<h2 class="sec-title">Si conoces a alguien con estas <span>señales</span></h2>
""", unsafe_allow_html=True)

col_si, col_no = st.columns(2)
with col_si:
    st.markdown("""
    <div class="info-box">
    <strong>✅ Cómo sí acercarte:</strong><br><br>
    • Elige un momento de calma y en privado<br>
    • Habla desde la preocupación: <em>"He notado que pareces estresado con lo del gym..."</em><br>
    • Escucha sin juzgar ni dar soluciones inmediatas<br>
    • Ofrece acompañarle a buscar orientación profesional<br>
    • Refuerza que pedir ayuda es una señal de fortaleza, no de debilidad
    </div>
    """, unsafe_allow_html=True)
with col_no:
    st.markdown("""
    <div class="warn-box">
    <strong>❌ Qué evitar:</strong><br><br>
    • No hagas comentarios sobre su peso, músculo o apariencia<br>
    • No digas "es solo que cuida mucho lo que come" o "está en racha fitness"<br>
    • No lo compares con otros hombres ni con su versión anterior<br>
    • No trates de ser su terapeuta — busca apoyo profesional<br>
    • No esperes a que "esté peor" para hablar del tema
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── UTCA ──────────────────────────────────────────────────────────────────────
col_utca, col_utca_img = st.columns([3, 2])
with col_utca:
    st.markdown("""
    <div class="utca-wrap">
        <div class="utca-title">🏥 ¿Listo para dar el siguiente paso?</div>
        <div class="utca-sub">Unidad de Trastornos de la Conducta Alimentaria · Hospital Zambrano Hellion</div>
        <p style="color:#B3D9F7; font-size:1rem; line-height:1.7; max-width:520px; margin-bottom:1.5rem;">
            La UTCA cuenta con médicos, psicólogos, nutriólogos y psiquiatras especializados en TCA.
            Atienden a hombres y mujeres, sin juicios. La recuperación es posible — y empieza con una llamada.
        </p>
        <div class="utca-grid">
            <div class="utca-item">📍 San Pedro Garza García, N.L.</div>
            <div class="utca-item">📞 81 8348 0000 · Ext. UTCA</div>
            <div class="utca-item">🕐 Lun–Vie · 8:00 am – 6:00 pm</div>
            <div class="utca-item">🚨 Urgencias 24/7 disponibles</div>
            <div class="utca-item">🎓 Tec Salud · Tec de Monterrey</div>
            <div class="utca-item">🤝 Equipo multidisciplinario</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with col_utca_img:
    st.markdown("""
    <div class="img-card" style="margin-top:0.5rem; height:100%;">
        <img src="https://images.unsplash.com/photo-1586773860418-d37222d8fce3?w=600&q=80"
             alt="Hospital" style="height:340px;">
        <div class="img-caption">Hospital Zambrano Hellion · Tec Salud</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── TESTIMONIOS ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="sec-label">💙 Voces reales</div>
<h2 class="sec-title">Hombres que <span>rompieron el silencio</span></h2>
<p class="sec-intro">Compartir tu historia puede darle valor a alguien más para pedir ayuda. Los testimonios son anónimos.</p>
""", unsafe_allow_html=True)

testimonios = cargar_testimonios()

with st.container():
    st.markdown('<div class="form-wrap">', unsafe_allow_html=True)
    st.markdown("#### ✍️ Comparte tu experiencia")
    st.markdown("*Tu testimonio puede ser la luz que alguien necesita. Puedes usar un seudónimo.*")

    col_n, col_r = st.columns([2, 1])
    with col_n:
        nombre_input = st.text_input("Nombre o seudónimo", placeholder="Ej: Carlos M., Anónimo, R.G....")
    with col_r:
        relacion = st.selectbox("Rol", [
            "Hombre en recuperación",
            "Familiar de alguien con TCA",
            "Amigo de alguien con TCA",
            "Profesional de salud",
            "Prefiero no decir",
        ])

    testimonio_input = st.text_area(
        "Tu testimonio",
        placeholder="Cuéntanos: ¿cómo te diste cuenta? ¿qué te ayudó? ¿cómo fue pedir ayuda? Tu experiencia importa.",
        height=140,
    )

    st.markdown("""
    <div class="info-box" style="font-size:0.87rem;">
    🔒 No se solicitan datos personales. Al enviar, aceptas que tu testimonio sea visible para otros visitantes.
    </div>
    """, unsafe_allow_html=True)

    if st.button("Publicar mi testimonio 💙"):
        if not nombre_input.strip():
            st.warning("Por favor escribe un nombre o seudónimo.")
        elif len(testimonio_input.strip()) < 30:
            st.warning("Tu testimonio es muy corto — comparte un poco más para que sea útil.")
        else:
            nuevo = {
                "nombre": nombre_input.strip(),
                "relacion": relacion,
                "texto": testimonio_input.strip(),
                "fecha": datetime.now().strftime("%d/%m/%Y"),
            }
            testimonios.insert(0, nuevo)
            guardar_testimonios(testimonios)
            st.success("✅ ¡Gracias! Tu testimonio ya está publicado.")
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

if testimonios:
    st.markdown(f"<br><strong style='color:#0D47A1;'>💬 {len(testimonios)} testimonio{'s' if len(testimonios)!=1 else ''} compartido{'s' if len(testimonios)!=1 else ''}</strong>", unsafe_allow_html=True)
    for t in testimonios:
        st.markdown(f"""
        <div class="test-card">
            <span class="test-comillas">"</span>
            <div class="test-texto">{t['texto']}</div>
            <div class="test-nombre">— {t['nombre']}</div>
            <div class="test-meta">{t.get('relacion','')} · {t.get('fecha','')}</div>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="info-box" style="text-align:center; padding:2rem;">
        💙 Sé el primero en compartir tu experiencia.
    </div>
    """, unsafe_allow_html=True)

# ── RECURSOS ──────────────────────────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="sec-label">📚 Más información</div>
<h2 class="sec-title">Recursos <span>adicionales</span></h2>
""", unsafe_allow_html=True)

r1, r2, r3 = st.columns(3)
recursos = [
    ("🏥", "UTCA Zambrano Hellion", "Unidad especializada en TCA. Hospital Zambrano Hellion, Tec Salud, San Pedro Garza García, N.L.", None),
    ("📞", "Línea de la Vida", "Crisis emocional y salud mental: 800 290 0024. Atención gratuita 24/7 en México.", None),
    ("🌐", "ACAB", "Recursos, guías y apoyo para personas con TCA y sus familias.", "https://www.acab.org"),
]
for col, (icono, titulo, desc, link) in zip([r1, r2, r3], recursos):
    with col:
        link_html = f'<br><a href="{link}" target="_blank" style="color:#1565C0; font-size:0.85rem; font-weight:600;">Visitar sitio →</a>' if link else ""
        st.markdown(f"""
        <div class="stat-card" style="text-align:left;">
            <div style="font-size:2rem; margin-bottom:8px;">{icono}</div>
            <div style="font-weight:700; color:#0D47A1; font-size:0.97rem; margin-bottom:5px;">{titulo}</div>
            <div style="font-size:0.88rem; color:#546E7A; line-height:1.5;">{desc}{link_html}</div>
        </div>
        """, unsafe_allow_html=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <strong style="color:#1565C0;">UTCA · Hospital Zambrano Hellion · Tec Salud</strong><br>
    Página desarrollada con fines educativos para la comunidad médica y la población general.<br>
    No reemplaza la consulta médica profesional. En crisis, llama al <strong>800 290 0024</strong> (Línea de la Vida).<br><br>
    <span style="font-size:0.79rem;">© 2024 · Proyecto académico · Medicina · Tec de Monterrey</span>
</div>
""", unsafe_allow_html=True)
