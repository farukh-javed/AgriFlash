import streamlit as st
from datetime import date, timedelta
from api_clients import safe_fetch_et

st.set_page_config(page_title="AgriFlash", page_icon="🌾⚡", layout="centered")

st.title("🌾⚡ AgriFlash")
st.write("Get quick insights into **Evapotranspiration (ET)** and irrigation advice using NASA POWER data or demo mode.")

# Mode selection
mode = st.radio("Choose data source:", ["Demo (offline, random values)", "Live (NASA POWER API)"])

lat = st.number_input("Enter Latitude", value=31.5)
lon = st.number_input("Enter Longitude", value=74.3)

if st.button("Fetch Data"):
    the_date = date.today() - timedelta(days=1)  # use yesterday
    selected_mode = "demo" if "Demo" in mode else "live"
    with st.spinner("Fetching data..."):
        data = safe_fetch_et(lat, lon, the_date, mode=selected_mode)

    st.success("✅ Data fetched successfully!")
    st.json(data)

    # Display advice
    st.subheader("💡 Irrigation Advice")
    st.write(f"**Status:** {data['status']}")
    st.info(data['advice'])
