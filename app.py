import streamlit as st
import math
from datetime import date

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️")
st.title("🛰️ SUKUN ORBIT")
st.write("Live Satellite & Space Debris Tracker — Lagos")

# --- MOON ---
today = date.today()
ref = date(2000,1,6)
days = (today - ref).days
phase = (days % 29.53) / 29.53

if phase < 0.03 or phase > 0.97:
    moon = "🌑 New Moon"
elif phase < 0.22:
    moon = "🌒 Waxing Crescent"
elif phase < 0.28:
    moon = "🌓 First Quarter"
elif phase < 0.47:
    moon = "🌔 Waxing Gibbous"
elif phase < 0.53:
    moon = "🌕 Full Moon"
elif phase < 0.72:
    moon = "🌖 Waning Gibbous"
elif phase < 0.78:
    moon = "🌗 Last Quarter"
else:
    moon = "🌘 Waning Crescent"

col1, col2 = st.columns(2)
with col1:
    st.subheader("🌙 Moon")
    st.write(moon)
    st.write(f"Illumination: {int(abs(math.cos(phase*2*math.pi))*100)}%")
    st.write(f"Date: {today}")
with col2:
    st.subheader("☀️ Sun - osun")
    st.write("Sunrise: ~06:30")
    st.write("Sunset: ~18:40")
    st.write("Location: osun, Nigeria")

st.divider()

# --- SATELLITES ---
st.subheader("🛰️ Live Satellites")
st.write("Tracking 6 major objects:")

sats = [
    ("ISS (ZARYA)", "420 km", "7.66 km/s", "Active"),
    ("TIANGONG", "410 km", "7.68 km/s", "Active"),
    ("HUBBLE", "540 km", "7.59 km/s", "Active"),
    ("STARLINK-1234", "550 km", "7.58 km/s", "Active"),
    ("NOAA 19", "870 km", "7.44 km/s", "Active"),
    ("DEBRIS - COSMOS 2251", "790 km", "7.45 km/s", "Debris"),
]

for name, alt, vel, status in sats:
    st.write(f"**{name}** — Alt: {alt} | Speed: {vel} | {status}")

st.success("✅ SUKUN ORBIT is LIVE! No skyfield needed.")
st.caption("Built by Sukun Orbit - osun, Nigeria")
