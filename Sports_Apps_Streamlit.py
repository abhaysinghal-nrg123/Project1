import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Sports E-Commerce Dashboard",
    page_icon="🏆",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.title {
    text-align:center;
    color:#1E3A8A;
    font-size:42px;
    font-weight:bold;
    padding:10px;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

.metric-card {
    background: white;
    padding:15px;
    border-radius:15px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.1);
}

.player-card {
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SAMPLE DATA (50 ROWS, 10 COLUMNS)
# =====================================================
np.random.seed(42)

sports = [
    "Cricket", "Football", "Tennis",
    "Basketball", "Badminton"
]

countries = [
    "India", "USA", "Australia",
    "England", "Germany"
]

names = [
    f"Player_{i}" for i in range(1, 51)
]

data = {
    "ID": range(1001, 1051),
    "Name": names,
    "Sport": np.random.choice(sports, 50),
    "Country": np.random.choice(countries, 50),
    "Age": np.random.randint(18, 40, 50),
    "Matches": np.random.randint(20, 300, 50),
    "Wins": np.random.randint(10, 250, 50),
    "Ranking": np.random.randint(1, 100, 50),
    "Salary($)": np.random.randint(50000, 500000, 50),
    "Rating": np.round(np.random.uniform(3.5, 5.0, 50), 2)
}

df = pd.DataFrame(data)

# =====================================================
# HEADER
# =====================================================
st.markdown(
    '<div class="title">🏆 Sports E-Commerce Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Search, Explore & Analyze Sportsmen Data</div>',
    unsafe_allow_html=True
)

# =====================================================
# SIDEBAR
# =====================================================
st.sidebar.title("🔎 Search Player")

search_option = st.sidebar.radio(
    "Search By",
    ["ID", "Name"]
)

# =====================================================
# METRICS
# =====================================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Players",
        len(df)
    )

with col2:
    st.metric(
        "Average Age",
        round(df["Age"].mean(), 1)
    )

with col3:
    st.metric(
        "Average Rating",
        round(df["Rating"].mean(), 2)
    )

with col4:
    st.metric(
        "Total Matches",
        int(df["Matches"].sum())
    )

st.divider()

# =====================================================
# SEARCH SECTION
# =====================================================
st.subheader("🎯 Search Sportsman")

if search_option == "ID":

    player_id = st.sidebar.number_input(
        "Enter Player ID",
        min_value=1001,
        max_value=1050,
        value=1001
    )

    result = df[df["ID"] == player_id]

else:

    player_name = st.sidebar.selectbox(
        "Select Player",
        df["Name"]
    )

    result = df[df["Name"] == player_name]

if not result.empty:

    st.success("Player Found ✅")

    player = result.iloc[0]

    st.markdown("### 👤 Player Details")

    c1, c2 = st.columns(2)

    with c1:
        st.info(f"**ID:** {player['ID']}")
        st.info(f"**Name:** {player['Name']}")
        st.info(f"**Sport:** {player['Sport']}")
        st.info(f"**Country:** {player['Country']}")
        st.info(f"**Age:** {player['Age']}")

    with c2:
        st.info(f"**Matches:** {player['Matches']}")
        st.info(f"**Wins:** {player['Wins']}")
        st.info(f"**Ranking:** {player['Ranking']}")
        st.info(f"**Salary:** ${player['Salary($)']:,}")
        st.info(f"**Rating:** {player['Rating']} ⭐")

st.divider()

# =====================================================
# VIEW ALL DATA
# =====================================================
st.subheader("📊 Sportsmen Database")

if st.button("View All Data"):

    st.dataframe(
        df,
        use_container_width=True
    )

# =====================================================
# DOWNLOAD DATA
# =====================================================
csv = df.to_csv(index=False)

st.download_button(
    label="⬇ Download Dataset",
    data=csv,
    file_name="sportsmen_data.csv",
    mime="text/csv"
)

st.divider()

# =====================================================
# ANALYTICS SECTION
# =====================================================
st.subheader("📈 Analytics Dashboard")

tab1, tab2, tab3 = st.tabs([
    "Bar Chart",
    "Pie Chart",
    "Scatter Plot"
])

# -----------------------------------------------------
# BAR CHART
# -----------------------------------------------------
with tab1:

    sport_count = (
        df.groupby("Sport")
        .size()
        .reset_index(name="Count")
    )

    fig = px.bar(
        sport_count,
        x="Sport",
        y="Count",
        color="Sport",
        title="Players by Sport"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------------------------------------
# PIE CHART
# -----------------------------------------------------
with tab2:

    country_count = (
        df.groupby("Country")
        .size()
        .reset_index(name="Players")
    )

    fig = px.pie(
        country_count,
        names="Country",
        values="Players",
        title="Players Distribution by Country"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------------------------------------
# SCATTER PLOT
# -----------------------------------------------------
with tab3:

    fig = px.scatter(
        df,
        x="Matches",
        y="Wins",
        size="Salary($)",
        color="Sport",
        hover_name="Name",
        title="Matches vs Wins Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# =====================================================
# TOP PLAYERS
# =====================================================
st.subheader("🏅 Top 10 Rated Players")

top_players = (
    df.sort_values(
        by="Rating",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_players,
    use_container_width=True
)

# =====================================================
# FOOTER
# =====================================================
st.markdown("""
---
### 🚀 Features Included

✔ Search Player by ID

✔ Search Player by Name

✔ View Complete Dataset

✔ Download CSV

✔ KPI Metrics

✔ Interactive Charts

✔ Top Rated Players Ranking

✔ Modern Dashboard UI

Built using Streamlit + Pandas + Plotly
""")