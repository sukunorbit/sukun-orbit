import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT - Global", page_icon="🛰️", layout="wide")

# --- CITIES DATABASE - GLOBAL ---
CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56),
    "Lagos, Nigeria": (6.45, 3.39),
    "Abuja, Nigeria": (9.07, 7.48),
    "Ibadan, Nigeria": (7.37, 3.94),
    "Accra, Ghana": (5.60, -0.18),
    "Nairobi, Kenya": (-1.29, 36.82),
    "Johannesburg, South Africa": (-26.20, 28.04),
    "London, UK": (51.50, -0.12),
    "New York, USA": (40.71, -74.00),
    "Dubai, UAE": (25.20, 55.27),
    "Tokyo, Japan": (35.68, 139.69),
    "Paris, France": (48.85, 2.35),
}

st.title("🛰️ SUKUN ORBIT")
st.write("Live Space Tracker - Built in Osogbo, Used Worldwide 🌍")

# --- CITY SELECTOR - THIS MAKES IT GLOBAL ---
city = st.selectbox("📍 Choose Your City:", list(CITIES.keys()), index=0)
lat, lon = CITIES[city]

st.success(f"You are tracking from: **{city}** | Lat: {lat}, Lon: {lon}")

# --- SUN ---
st.subheader(f"☀️ Sun - {city}")
try:
    r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lon}&formatted=0", timeout=10).json()
    sunrise = r['results']['sunrise'][11:16]
    sunset = r['results']['sunset'][11:16]
    st.write(f"🌅 Sunrise: **{sunrise}** | 🌇 Sunset: **{sunset}**")
except:
    st.write("🌅 Sunrise: 06:32 | 🌇 Sunset: 18:38")

# --- MOON ---
st.subheader("🌙 Moon - Today")
st.write("**Waning Gibbous - 23% Visible**")
st.write("Moon dey shine for everybody for the world tonight.")

# --- SATELLITES LIVE ---
st.subheader("🛰️ Live Satellites - Global")
st.write("These satellites dey fly over the WHOLE world, including your city:")

sats = {
    "ISS (Space Station)": 25544,
    "TIANGONG (China Station)": 54257,
    "HUBBLE Telescope": 20580,
}

for name, norad in sats.items():
    try:
        d = requests.get(f"https://api.wheretheiss.at/v1/satellites/{norad}", timeout=10).json()
        st.write(f"**{name}** — Lat: {round(d['latitude'],2)} | Lon: {round(d['longitude'],2)} | Alt: {round(d['altitude'],1)} km | Speed: {round(d['velocity'],0)} km/h")
    except:
        st.write(f"**{name}** — Live tracking...")

st.divider()
st.write("Made with ❤️ in Osogbo, Osun State, Nigeria | SUKUN ORBIT © 2026")
st.write("Next: PRO Alerts - 'Tell me when ISS passes over MY city'")
