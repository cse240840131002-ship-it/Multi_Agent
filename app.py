"""
app.py
-------
Professional Streamlit UI for the multi-agent research pipeline (pipeline.py)

Run with:
    streamlit run app.py

Keep this file in the SAME folder as pipeline.py, agents.py, tools.py,
pdf_generator.py so the imports resolve correctly.
"""

import traceback
from datetime import datetime

import streamlit as st

from pipeline import run_research_pipeline

# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="Aether — Multi-Agent Research System",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================================
# DESIGN SYSTEM — CSS
# ============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

    :root{
        --bg:            #0E1320;
        --bg-alt:        #131A2B;
        --surface:       #171F33;
        --surface-hi:    #1E2740;
        --border:        #29334D;
        --text:          #E9ECF4;
        --text-muted:    #8891A8;
        --accent:        #E8A33D;
        --accent-soft:   #E8A33D22;
        --accent-2:      #5B8DEF;
        --success:       #4ADE80;
        --danger:        #F0665E;
    }

    html, body, [class*="css"]  { color: var(--text); }
    .stApp{
        background:
            radial-gradient(circle at 12% -10%, #1B2440 0%, transparent 45%),
            radial-gradient(circle at 88% 0%, #17203A 0%, transparent 40%),
            var(--bg);
    }

    /* ---------- Global type ---------- */
    h1,h2,h3, .display-font{
        font-family:'Space Grotesk', sans-serif !important;
        letter-spacing:-0.01em;
    }
    p, span, div, label, .stMarkdown{
        font-family:'Inter', sans-serif;
    }
    code, .mono{
        font-family:'JetBrains Mono', monospace !important;
    }

    /* ---------- Hide default chrome ---------- */
    #MainMenu {visibility:hidden;}
    footer {visibility:hidden;}
    header {visibility:hidden;}
    .block-container{ padding-top:2.2rem; max-width:1180px; }

    /* ---------- Hero ---------- */
    .eyebrow{
        font-family:'JetBrains Mono', monospace;
        font-size:0.72rem;
        letter-spacing:0.18em;
        color:var(--accent);
        text-transform:uppercase;
        margin-bottom:0.4rem;
        display:flex; align-items:center; gap:8px;
    }
    .eyebrow::before{
        content:"";
        width:7px; height:7px; border-radius:50%;
        background:var(--accent);
        box-shadow:0 0 8px var(--accent);
        display:inline-block;
    }
    .hero-title{
        font-size:2.6rem;
        font-weight:700;
        color:var(--text);
        margin:0 0 0.4rem 0;
        line-height:1.1;
    }
    .hero-title .accent{ color:var(--accent); }
    .hero-sub{
        color:var(--text-muted);
        font-size:1.02rem;
        max-width:640px;
        margin-bottom:1.6rem;
        line-height:1.55;
    }

    /* ---------- Pipeline tracker ---------- */
    .pipeline-track{
        display:flex;
        align-items:center;
        gap:0;
        margin:1.6rem 0 2.2rem 0;
        background:var(--surface);
        border:1px solid var(--border);
        border-radius:14px;
        padding:1.1rem 1.4rem;
    }
    .stage{
        flex:1;
        display:flex;
        flex-direction:column;
        gap:4px;
        position:relative;
    }
    .stage-num{
        font-family:'JetBrains Mono', monospace;
        font-size:0.7rem;
        color:var(--accent);
        letter-spacing:0.08em;
    }
    .stage-name{
        font-size:0.88rem;
        font-weight:600;
        color:var(--text);
    }
    .stage-desc{
        font-size:0.74rem;
        color:var(--text-muted);
    }
    .stage-divider{
        width:28px; height:1px;
        background:var(--border);
        margin:0 6px;
    }

    /* ---------- Cards ---------- */
    .glass-card{
        background:var(--surface);
        border:1px solid var(--border);
        border-radius:14px;
        padding:1.4rem 1.6rem;
    }

    /* ---------- Metric chips ---------- */
    .chip-row{ display:flex; gap:10px; flex-wrap:wrap; margin-bottom:1rem; }
    .chip{
        background:var(--surface-hi);
        border:1px solid var(--border);
        border-radius:999px;
        padding:6px 14px;
        font-family:'JetBrains Mono', monospace;
        font-size:0.76rem;
        color:var(--text-muted);
    }
    .chip b{ color:var(--accent); }

    /* ---------- Streamlit widget overrides ---------- */
    .stTextInput input{
        background:var(--surface) !important;
        border:1px solid var(--border) !important;
        border-radius:10px !important;
        color:var(--text) !important;
        padding:0.85rem 1rem !important;
        font-size:0.95rem !important;
    }
    .stTextInput input:focus{
        border-color:var(--accent) !important;
        box-shadow:0 0 0 1px var(--accent) !important;
    }
    .stButton>button, .stFormSubmitButton>button{
        background:linear-gradient(135deg, var(--accent), #D98A22) !important;
        color:#141414 !important;
        border:none !important;
        border-radius:10px !important;
        font-weight:600 !important;
        padding:0.75rem 1.4rem !important;
        letter-spacing:0.01em;
        transition:transform .15s ease, box-shadow .15s ease;
        box-shadow:0 4px 18px -6px #E8A33D66;
    }
    .stButton>button:hover, .stFormSubmitButton>button:hover{
        transform:translateY(-1px);
        box-shadow:0 6px 22px -6px #E8A33D99;
    }
    .stDownloadButton>button{
        background:var(--surface-hi) !important;
        color:var(--text) !important;
        border:1px solid var(--border) !important;
        border-radius:10px !important;
        font-weight:500 !important;
    }
    .stTabs [data-baseweb="tab-list"]{
        gap:4px;
        border-bottom:1px solid var(--border);
    }
    .stTabs [data-baseweb="tab"]{
        color:var(--text-muted);
        font-family:'Inter', sans-serif;
        font-weight:500;
        font-size:0.9rem;
    }
    .stTabs [aria-selected="true"]{
        color:var(--accent) !important;
        border-bottom:2px solid var(--accent) !important;
    }
    section[data-testid="stSidebar"]{
        background:var(--bg-alt);
        border-right:1px solid var(--border);
    }
    .stStatus{
        background:var(--surface) !important;
        border:1px solid var(--border) !important;
        border-radius:12px !important;
    }
    hr{ border-color:var(--border) !important; }

    /* ---------- Sidebar history item ---------- */
    .hist-item{
        border-left:2px solid var(--accent);
        padding:4px 0 4px 10px;
        margin-bottom:6px;
        font-size:0.8rem;
        color:var(--text-muted);
    }
    .hist-item b{ color:var(--text); font-weight:500; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================================
# SESSION STATE
# ============================================================================
if "pipeline_state" not in st.session_state:
    st.session_state.pipeline_state = None
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""
if "history" not in st.session_state:
    st.session_state.history = []

PIPELINE_STAGES = [
    ("01", "Search", "Finds top sources", "🔍"),
    ("02", "Read", "Scrapes best URL", "📄"),
    ("03", "Write", "Drafts the report", "✍️"),
    ("04", "Critique", "Reviews the draft", "🧐"),
]

# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown(
        "<div style='display:flex;align-items:center;gap:8px;margin-bottom:6px;'>"
        "<span style='font-size:1.3rem;color:var(--accent);'>◆</span>"
        "<span style='font-family:Space Grotesk,sans-serif;font-weight:700;"
        "font-size:1.15rem;'>Aether</span></div>",
        unsafe_allow_html=True,
    )
    st.caption("Autonomous multi-agent research system")

    st.markdown("---")
    st.markdown("**Pipeline architecture**")
    for num, name, desc, icon in PIPELINE_STAGES:
        st.markdown(
            f"<div style='margin-bottom:10px;'>"
            f"<span class='mono' style='color:var(--accent);font-size:0.72rem;'>{num}</span> "
            f"&nbsp;{icon}&nbsp;<b>{name}</b><br>"
            f"<span style='color:var(--text-muted);font-size:0.78rem;'>{desc}</span></div>",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.markdown("**Session history**")
    if st.session_state.history:
        for h in reversed(st.session_state.history[-8:]):
            st.markdown(
                f"<div class='hist-item'><b>{h['topic'][:34]}</b><br>{h['time']}</div>",
                unsafe_allow_html=True,
            )
    else:
        st.caption("No runs yet this session.")

# ============================================================================
# HERO
# ============================================================================
st.markdown("<div class='eyebrow'>Multi-agent · LangChain / LangGraph</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='hero-title'>Research, delegated to <span class='accent'>agents</span>.</div>",
    unsafe_allow_html=True,
)
st.markdown(
    "<div class='hero-sub'>Enter a topic and four specialized agents take over — "
    "sourcing, reading, drafting, and reviewing — so you get a critiqued, "
    "ready-to-use report in one pass.</div>",
    unsafe_allow_html=True,
)

# Pipeline tracker (visual reference of the 4 stages)
track_html = "<div class='pipeline-track'>"
for i, (num, name, desc, icon) in enumerate(PIPELINE_STAGES):
    track_html += (
        f"<div class='stage'>"
        f"<span class='stage-num'>{num} · {icon}</span>"
        f"<span class='stage-name'>{name}</span>"
        f"<span class='stage-desc'>{desc}</span>"
        f"</div>"
    )
    if i < len(PIPELINE_STAGES) - 1:
        track_html += "<div class='stage-divider'></div>"
track_html += "</div>"
st.markdown(track_html, unsafe_allow_html=True)

# ============================================================================
# INPUT FORM
# ============================================================================
with st.form(key="research_form", border=False):
    col1, col2 = st.columns([5, 1.2])
    with col1:
        topic = st.text_input(
            "Research topic",
            placeholder="e.g. Impact of AI on renewable energy adoption",
            label_visibility="collapsed",
        )
    with col2:
        submitted = st.form_submit_button("Run pipeline →", use_container_width=True)

# ============================================================================
# RUN PIPELINE
# ============================================================================
if submitted:
    if not topic.strip():
        st.warning("Enter a topic before running the pipeline.")
    else:
        st.session_state.last_topic = topic
        status_box = st.status("Initializing agents...", expanded=True)
        try:
            status_box.write("🔍  **Search agent** — gathering top sources...")
            status_box.write("📄  **Reader agent** — scraping the most relevant URL...")
            status_box.write("✍️  **Writer chain** — drafting the report...")
            status_box.write("🧐  **Critic chain** — reviewing the draft...")

            # run_research_pipeline runs all 4 steps internally (blocking call)
            result_state = run_research_pipeline(topic)

            st.session_state.pipeline_state = result_state
            st.session_state.history.append(
                {"topic": topic, "time": datetime.now().strftime("%H:%M:%S")}
            )
            status_box.update(label="Pipeline complete", state="complete", expanded=False)

        except Exception as e:
            status_box.update(label="Pipeline failed", state="error", expanded=True)
            st.error(f"An error occurred while running the pipeline: {e}")
            with st.expander("Full error trace"):
                st.code(traceback.format_exc())

# ============================================================================
# RESULTS
# ============================================================================
state = st.session_state.pipeline_state

if state:
    report_text = str(state.get("report", "") or "")
    feedback_text = str(state.get("Feedback", "") or "")
    search_text = str(state.get("search_result", "") or "")
    scraped_text = str(state.get("scraped_content", "") or "")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"<div class='eyebrow'>Result</div>"
        f"<h3 style='margin-top:0;'>{st.session_state.last_topic}</h3>",
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class='chip-row'>
            <div class='chip'>Words &nbsp;<b>{len(report_text.split())}</b></div>
            <div class='chip'>Sources referenced &nbsp;<b>{search_text.count('http')}</b></div>
            <div class='chip'>Generated &nbsp;<b>{datetime.now().strftime('%d %b, %H:%M')}</b></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_report, tab_feedback, tab_search, tab_scraped = st.tabs(
        ["📝  Final Report", "🧐  Critic Feedback", "🔍  Search Results", "📄  Scraped Content"]
    )

    with tab_report:
        st.markdown(report_text if report_text else "_No report generated._")
        dl1, dl2 = st.columns(2)
        with dl1:
            st.download_button(
                "⬇ Download as .txt",
                data=report_text,
                file_name=f"report_{st.session_state.last_topic[:30].replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True,
            )
        with dl2:
            st.download_button(
                "⬇ Download as .md",
                data=report_text,
                file_name=f"report_{st.session_state.last_topic[:30].replace(' ', '_')}.md",
                mime="text/markdown",
                use_container_width=True,
            )

    with tab_feedback:
        st.markdown(feedback_text if feedback_text else "_No feedback generated._")

    with tab_search:
        st.markdown(search_text if search_text else "_No search result available._")

    with tab_scraped:
        st.markdown(scraped_text if scraped_text else "_No scraped content available._")

else:
    st.markdown(
        "<div class='glass-card' style='text-align:center; color:var(--text-muted); "
        "padding:2.6rem;'>Run a topic above to see the report here.</div>",
        unsafe_allow_html=True,
    )