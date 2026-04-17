import time
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# ================= PAGE SETUP =================
st.set_page_config(
    page_title="Live Revenue Pulse Dashboard",
    layout="wide"
)

st.title("📊 Live Revenue Pulse Dashboard")

# ================= DATABASE CONFIG =================
DB_USER = "root"
DB_PASSWORD = "Krishna@1995"   # your MySQL password
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "live_revenue_pulse"

encoded_password = quote_plus(DB_PASSWORD)

engine = create_engine(
    f"mysql+mysqlconnector://{DB_USER}:{encoded_password}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ================= SIDEBAR FILTER (CREATE ONCE) =================
st.sidebar.header("🔎 Filters")

city_df = pd.read_sql("SELECT DISTINCT city FROM sales", engine)
cities = sorted(city_df["city"].tolist())

selected_city = st.sidebar.selectbox(
    "Select City",
    ["All"] + cities,
    key="city_filter_unique"
)

# ================= LIVE DASHBOARD =================
placeholder = st.empty()

while True:
    with placeholder.container():

        # ---------- DYNAMIC FILTER ----------
        condition = ""
        if selected_city != "All":
            condition = f"WHERE city = '{selected_city}'"

        # ---------- LOAD RECENT SALES ----------
        sales_query = f"""
        SELECT *
        FROM sales
        {condition}
        ORDER BY sale_time DESC
        LIMIT 50
        """
        df = pd.read_sql(sales_query, engine)

        # ---------- LOAD WEATHER ----------
        weather_query = f"""
        SELECT *
        FROM weather_live
        {condition}
        """
        weather_df = pd.read_sql(weather_query, engine)

        # ---------- TOTAL ORDERS (ALL TIME) ✅ FIX ----------
        orders_query = f"""
        SELECT COUNT(*) AS total_orders
        FROM sales
        {condition}
        """
        orders_df = pd.read_sql(orders_query, engine)
        total_orders = orders_df["total_orders"][0]

        # ---------- TOTAL REVENUE (LIVE VIEW) ----------
        total_revenue = df["price"].sum()

        # ---------- KPI METRICS ----------
        st.header("📌 Key Metrics")
        col1, col2 = st.columns(2)
        col1.metric("💰 Total Revenue", f"₹ {total_revenue:,.0f}")
        col2.metric("🧾 Total Orders", total_orders)

        st.divider()

        # ---------- LIVE SALES FEED ----------
        st.header("🧾 Live Sales Feed")
        st.dataframe(df)

        # ---------- SALES BY PRODUCT ----------
        st.subheader("📊 Orders by Product")
        st.bar_chart(df.groupby("product").size())

        st.divider()

        # ---------- WEATHER ALERT ----------
        st.header("🌍 External Impact – Weather")

        weather_risk = weather_df["weather_condition"].isin(
            ["Rain", "Heat"]
        ).any()

        if weather_risk:
            st.error("⚠ Weather Alert – Sales at Risk")
        else:
            st.success("✅ Weather Normal – No Risk")

        # ---------- WEATHER TABLE ----------
        st.subheader("🌦 City-wise Weather Conditions")
        st.dataframe(weather_df)

        st.caption(f"Last refreshed at: {pd.Timestamp.now()}")

    # ---------- AUTO REFRESH ----------
    time.sleep(30)