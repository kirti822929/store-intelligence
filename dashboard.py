import streamlit as st
import requests
import time
import pandas as pd

st.set_page_config(
    page_title="Store Intelligence Dashboard",
    page_icon="🏪",
    layout="wide"
)

st.markdown("""
<style>
/* ─── Base ─────────────────────────────────────── */
.block-container { padding-top: 2rem !important; }
[data-testid="stAppViewContainer"] { background: #0D1117; }

/* ─── Header ────────────────────────────────────── */
.dash-header {
    text-align: center;
    padding: 1.5rem 0 1rem;
    border-bottom: 1px solid #1f2937;
    margin-bottom: 2rem;
}
.dash-title {
    font-size: 2rem;
    font-weight: 700;
    color: #F9FAFB;
    letter-spacing: -0.5px;
}
.dash-sub {
    font-size: 0.85rem;
    color: #6B7280;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-top: 4px;
}
.live-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    font-size: 0.75rem;
    font-weight: 500;
    color: #34D399;
    background: rgba(52, 211, 153, 0.1);
    border: 1px solid rgba(52, 211, 153, 0.3);
    padding: 4px 14px;
    border-radius: 999px;
    margin-top: 10px;
}
.live-dot {
    width: 7px; height: 7px;
    background: #34D399;
    border-radius: 50%;
    display: inline-block;
    animation: blink 1.5s infinite;
}
@keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
}

/* ─── Metric Cards ───────────────────────────────── */
.metric-card {
    background: #111827;
    border: 1px solid #1f2937;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    position: relative;
    overflow: hidden;
}
.metric-icon {
    font-size: 1.4rem;
    width: 40px; height: 40px;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 2px;
}
.metric-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #6B7280;
}
.metric-value {
    font-size: 2.6rem;
    font-weight: 700;
    line-height: 1;
    color: #F9FAFB;
}
.metric-delta {
    font-size: 0.75rem;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 4px;
}

/* card accent colors */
.accent-blue  .metric-icon { background: rgba(59,130,246,0.15); color: #60A5FA; }
.accent-amber .metric-icon { background: rgba(251,191,36,0.12); color: #FBBF24; }
.accent-green .metric-icon { background: rgba(52,211,153,0.12); color: #34D399; }
.accent-pink  .metric-icon { background: rgba(236,72,153,0.12); color: #F472B6; }
.accent-blue  .metric-delta { color: #60A5FA; }
.accent-amber .metric-delta { color: #FBBF24; }
.accent-green .metric-delta { color: #34D399; }
.accent-pink  .metric-delta  { color: #F472B6; }
.accent-blue  { border-top: 2px solid #3B82F6; }
.accent-amber { border-top: 2px solid #FBBF24; }
.accent-green { border-top: 2px solid #34D399; }
.accent-pink  { border-top: 2px solid #EC4899; }

/* ─── Info Panels ────────────────────────────────── */
.panel {
    background: #111827;
    border: 1px solid #1f2937;
    border-radius: 16px;
    padding: 20px;
    height: 100%;
}
.panel-title {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #6B7280;
    margin-bottom: 16px;
}
.occ-label-row {
    display: flex;
    justify-content: space-between;
    font-size: 0.85rem;
    color: #9CA3AF;
    margin-bottom: 8px;
}
.occ-bar-bg {
    height: 8px;
    background: #1f2937;
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 8px;
}
.occ-bar-fill {
    height: 100%;
    border-radius: 999px;
}
.occ-fill-low  { background: #34D399; }
.occ-fill-mid  { background: #FBBF24; }
.occ-fill-high { background: #F87171; }
.occ-cap-row {
    display: flex;
    justify-content: space-between;
    font-size: 0.75rem;
    color: #6B7280;
}

.summary-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid #1f2937;
    font-size: 0.88rem;
}
.summary-row:last-child { border-bottom: none; }
.s-label { color: #9CA3AF; }
.s-val   { font-weight: 600; color: #F9FAFB; }

/* ─── Footer ─────────────────────────────────────── */
.dash-footer {
    text-align: center;
    font-size: 0.73rem;
    color: #374151;
    padding: 1.5rem 0 0.5rem;
    border-top: 1px solid #1f2937;
    margin-top: 2rem;
}

hr { display: none !important; }
</style>
""", unsafe_allow_html=True)


def render_header():
    st.markdown("""
    <div class="dash-header">
        <div class="dash-title">🏪 Store Intelligence</div>
        <div class="dash-sub">Real-time retail analytics platform</div>
        <div style="display:flex;justify-content:center;margin-top:10px;">
            <span class="live-badge">
                <span class="live-dot"></span>
                System live
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def occ_color_class(pct):
    if pct > 80:
        return "occ-fill-high"
    elif pct > 60:
        return "occ-fill-mid"
    return "occ-fill-low"


def render_metrics(data):
    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (c1, "accent-blue",  "🚪", "Entries",        data["entries"],         "↑ +12 this hour"),
        (c2, "accent-amber", "🚶", "Exits",           data["exits"],           "↑ +8 this hour"),
        (c3, "accent-green", "👥", "Occupancy",       data["occupancy"],       "✓ Within limit"),
        (c4, "accent-pink",  "🆔", "Unique visitors", data["unique_visitors"], "Today so far"),
    ]

    for col, accent, icon, label, value, delta in cards:
        with col:
            st.markdown(f"""
            <div class="metric-card {accent}">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-delta">{delta}</div>
            </div>
            """, unsafe_allow_html=True)


def render_panels(data):
    occ = data["occupancy"]
    capacity = 100
    pct = min(100, round((occ / capacity) * 100))
    fill_class = occ_color_class(pct)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="panel">
            <div class="panel-title">📊 Current occupancy</div>
            <div class="occ-label-row">
                <span>{occ} people inside</span>
                <span style="font-weight:600;color:{'#34D399' if pct<=60 else '#FBBF24' if pct<=80 else '#F87171'}">
                    {pct}%
                </span>
            </div>
            <div class="occ-bar-bg">
                <div class="occ-bar-fill {fill_class}" style="width:{pct}%"></div>
            </div>
            <div class="occ-cap-row">
                <span>Max capacity: {capacity}</span>
                <span>{capacity - occ} spots available</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="panel">
            <div class="panel-title">📋 Quick summary</div>
            <div class="summary-row">
                <span class="s-label">🚪 Total entries</span>
                <span class="s-val">{data['entries']}</span>
            </div>
            <div class="summary-row">
                <span class="s-label">🚶 Total exits</span>
                <span class="s-val">{data['exits']}</span>
            </div>
            <div class="summary-row">
                <span class="s-label">👥 Occupancy now</span>
                <span class="s-val">{data['occupancy']}</span>
            </div>
            <div class="summary-row">
                <span class="s-label">🆔 Unique visitors</span>
                <span class="s-val">{data['unique_visitors']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

def render_heatmap():

    try:
        heatmap = requests.get(
            "http://127.0.0.1:8000/stores/demo-store/heatmap",
            timeout=3
        ).json()

        if len(heatmap["heatmap"]) == 0:
            return

        st.subheader("🔥 Zone Heatmap")

        df = pd.DataFrame(
            heatmap["heatmap"]
        )

        st.bar_chart(
            df.set_index("zone")
        )

        # Business Insights
        top_zone = df.loc[
            df["visit_count"].idxmax()
        ]

        total_visits = int(
            df["visit_count"].sum()
        )

        col1, col2 = st.columns(2)

        with col1:
            st.success(
                f"🏆 Most Visited Zone: {top_zone['zone']}"
            )

        with col2:
            st.info(
                f"📈 Total Zone Visits: {total_visits}"
            )

    except Exception:
        st.warning(
            "Heatmap data unavailable"
        )

   
     
def render_anomalies():

    try:

        anomalies = requests.get(
            "http://127.0.0.1:8000/stores/demo-store/anomalies"
        ).json()

        st.subheader("🚨 Anomalies")

        if anomalies["anomalies"]:

            for a in anomalies["anomalies"]:
                st.error(a)

        else:
            st.success(
                "No anomalies detected"
            )

    except:
        st.warning(
            "Anomaly service unavailable"
        )
        
def render_funnel():

    try:

        funnel = requests.get(
            "http://127.0.0.1:8000/stores/demo-store/funnel"
        ).json()["funnel"]

        st.subheader("📊 Store Funnel")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Entered Store",
            funnel["entered_store"]
        )

        col2.metric(
            "Completed Visit",
            funnel["completed_visit"]
        )

        col3.metric(
            "Conversion %",
            f"{funnel['conversion_rate']}%"
        )

    except:
        st.warning("Funnel data unavailable")        
def render_footer():
    st.markdown("""
    <div class="dash-footer">
        Auto-refreshes every 5 seconds &nbsp;·&nbsp; Powered by Store Intelligence v2
    </div>
    """, unsafe_allow_html=True)


# ─── Main Loop ──────────────────────────────────────────────────
render_header()

placeholder = st.empty()

while True:
    try:

        data = requests.get(
            "http://127.0.0.1:8000/metrics",
            timeout=3
        ).json()

        with placeholder.container():

            render_metrics(data)

            st.markdown(
                "<div style='height:16px'></div>",
                unsafe_allow_html=True
            )

            render_panels(data)

            st.markdown(
                "<div style='height:20px'></div>",
                unsafe_allow_html=True
            )

            render_heatmap()
            render_anomalies()
            render_funnel()
            render_footer()

    except requests.exceptions.ConnectionError:

        with placeholder.container():

            st.markdown("""
            <div style="text-align:center;padding:3rem;background:#111827;border:1px solid #1f2937;
                        border-radius:16px;color:#F87171;">
                ⚠️ Cannot connect to backend
            </div>
            """, unsafe_allow_html=True)

    except Exception as e:

        with placeholder.container():
            st.error(f"Error: {e}")

    time.sleep(5)