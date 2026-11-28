import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from gii.config import SYSTEMS, DEPARTMENTS, BRANCH_COUNTS, PLANNED_AGENT_SLOTS, SOURCES, TRIAL_DAYS
from gii.market_data import fetch_market_snapshot, fetch_gold_history
from gii.storage import init_db, save_local_quote, latest_local_quote, forecasts
from gii.news import fetch_news
from gii.registry import BRANCH_REGISTRY

st.set_page_config(page_title="GII – Gold Data", page_icon="🟡", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
html,body,[class*="css"]{font-family:Inter,sans-serif}
.stApp{background:linear-gradient(145deg,#101114 0%,#17191e 65%,#211b10 100%);color:#f4f0e6}
h1,h2,h3{color:#e7bd58!important}
[data-testid="stMetric"]{background:#202127;border:1px solid #4b3c1c;padding:16px;border-radius:14px}
</style>""", unsafe_allow_html=True)
init_db()

st.sidebar.markdown("# 🟡 GII")
st.sidebar.caption("GOLD DATA · INTELLIGENCE INSTITUTE")
page = st.sidebar.radio("ناوەڕۆک", ["داشبۆرد", "بازاڕ و نرخ", "هەواڵ", "زێڕی هەولێر", "پێشبینی و وردبینی", "ساختاری دامەزراوە", "سەرچاوەکان"])
st.sidebar.info("ماوەی تاقیکردنەوە: 90 ڕۆژ · زانیارییە، نەک ڕاوێژی مامەڵەکردن")
st.title("🟡 GII – GOLD DATA")
st.caption("Global Gold Intelligence · Erbil / Asia-Baghdad")
now = datetime.now(ZoneInfo("Asia/Baghdad"))
st.caption(f"کاتی سیستەم: {now:%Y-%m-%d %H:%M:%S} · نرخی بازاڕ بە پێی کاتی سەرچاوە نیشان دەدرێت")

if page in ["داشبۆرد", "بازاڕ و نرخ"]:
    st.subheader("چاودێری بازاڕی جیهانی")
    if st.button("نوێکردنەوەی داتا", type="primary"):
        st.cache_data.clear()
    @st.cache_data(ttl=300, show_spinner=False)
    def snapshot():
        return fetch_market_snapshot()
    with st.spinner("هەوڵدان بۆ وەرگرتنی داتای بازاڕ..."):
        market = snapshot()
    if market.empty:
        st.warning("هیچ داتایەک بەردەست نییە. دواتر هەوڵ بدەوە.")
    else:
        cols = st.columns(4)
        for i, row in market.head(4).iterrows():
            with cols[i]:
                value = f"{row['price']:,.2f}" if pd.notna(row["price"]) else "بەردەست نییە"
                delta = f"{row['change_pct']:+.2f}%" if pd.notna(row["change_pct"]) else None
                st.metric(row["market"], value, delta)
        st.dataframe(market, use_container_width=True, hide_index=True)
        st.caption("سەرچاوەی نرخەکان Yahoo Finance ـە؛ نرخەکان indicative ـن و جێگرەوەی feed ـی فەرمیی مامەڵەکردن نین.")
    hist = fetch_gold_history()
    if not hist.empty and "Close" in hist:
        st.subheader("مێژووی XAU/USD")
        st.plotly_chart(px.line(hist, x=hist.columns[0], y="Close", title="Gold spot · USD / troy ounce"), use_container_width=True)
    else:
        st.info("مێژووی نرخ بۆ ئێستا بەردەست نییە.")

elif page == "هەواڵ":
    st.subheader("چاودێری هەواڵی جیهانی")
    st.caption("سەردێڕەکان لە RSS کۆدەکرێنەوە؛ بۆ خوێندنەوە و پشتڕاستکردنەوە سەردانی سەرچاوەی ڕەسەن بکە.")
    @st.cache_data(ttl=900, show_spinner=False)
    def news_items():
        return fetch_news()
    items = news_items()
    if not items:
        st.warning("هەواڵ بەردەست نییە؛ پەیوەندی ئینتەرنێت یان RSS پشکنە.")
    for item in items:
        st.markdown("**" + item["topic"] + " · " + item["source"] + "**")
        if item["url"]:
            st.markdown("[" + item["title"] + "](" + item["url"] + ")")
        else:
            st.write(item["title"])
        st.caption(item["published"])
        st.divider()

elif page == "زێڕی هەولێر":
    st.subheader("نرخی زێڕی هەولێر")
    st.warning("نرخی بازاڕی هەولێر بە شێوەی ئۆتۆماتیک پشتڕاست نەکراوەتەوە. ژمارەی خوارەوە تەنها کاتێک تۆمار بکە کە لە سەرچاوەیەکی ناوخۆیی باوەڕپێکراو وەرتگرتووە.")
    with st.form("local_quote"):
        price = st.number_input("نرخ", min_value=0.0, step=1000.0)
        unit = st.selectbox("یەکە", ["IQD / مثقال", "IQD / gram", "IQD / 21K مثقال", "IQD / 24K gram"])
        source = st.text_input("سەرچاوە (ناوی دوکان/سەندیکا/لینک)")
        submitted = st.form_submit_button("تۆمارکردنی نرخ")
        if submitted:
            if price > 0 and source.strip():
                save_local_quote("Erbil", price, unit, source.strip(), datetime.now(timezone.utc).isoformat())
                st.success("نرخەکە تۆمار کرا.")
            else:
                st.error("نرخ و سەرچاوە پێویستن.")
    q = latest_local_quote()
    if q:
        st.metric("دوایین نرخی تۆمارکراو", f"{q['price']:,.0f} {q['unit']}")
        st.caption(f"سەرچاوە: {q['source']} · کاتی تۆمار: {q['observed_at']}")
    else:
        st.info("هێشتا هیچ نرخی ناوخۆیی تۆمار نەکراوە.")

elif page == "پێشبینی و وردبینی":
    st.subheader("پێشبینی و پێوانەکردنی وردی")
    st.warning("مۆدێلی پێشبینی هێشتا لە قۆناغی دامەزراندندا نییە. تا کاتێک داتای مێژوویی پاک و پشکنراو و backtest نەبێت، هیچ ژمارەیەک وەک پێشبینیی باوەڕپێکراو پیشان نادرێت.")
    rows = forecasts()
    st.dataframe(pd.DataFrame(rows) if rows else pd.DataFrame(columns=["created_at","horizon_days","predicted_price","actual_price","model"]), use_container_width=True)

elif page == "ساختاری دامەزراوە":
    st.subheader("پلانی دامەزراوەی GII")
    a,b,c = st.columns(3)
    a.metric("سیستەمی سەرەکی", len(SYSTEMS))
    b.metric("بەشی سەرەکی", len(DEPARTMENTS))
    c.metric("لقی پلاندانراو", sum(BRANCH_COUNTS))
    st.metric("شوێنی ئەیجێنت لە پلانداناندا", f"{sum(len(b['agents']) for b in BRANCH_REGISTRY):,}")
    st.caption("ئەم ژمارانە پلانی دامەزراوەن؛ واتای ئەوە نییە 1,844 مۆدێلی AI بە شێوەی live کار دەکەن. هەر ئەیجێنتێک پێویستی بە ئەرک، داتا، runtime و تێچووی دیاریکراو هەیە.")
    st.markdown("**10 سیستەمی سەرەکی**")
    st.write(" · ".join(SYSTEMS))
    st.markdown("**20 بەش**")
    st.dataframe(pd.DataFrame({"بەش":DEPARTMENTS,"لقی پلاندانراو":BRANCH_COUNTS}), use_container_width=True, hide_index=True)

elif page == "سەرچاوەکان":
    st.subheader("کاتەلۆگی سەرچاوەکان")
    st.caption(f"{len(SOURCES)} سەرچاوەی سەرەتایی تۆمارکراون. گەیشتن بە 100 سەرچاوە تەنها دوای پشکنینی بەردەوامی، مۆڵەت و کوالیتی داتا.")
    st.dataframe(pd.DataFrame(SOURCES, columns=["ناو","لینک","جۆری داتا"]), use_container_width=True, hide_index=True)

st.divider()
st.caption("GII – Gold Data · Research & information only · Not investment advice · Data may be delayed or unavailable.")
