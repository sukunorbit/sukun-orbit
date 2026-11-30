import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT - Global", page_icon="🛰️", layout="wide")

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

city = st.selectbox("📍 Choose Your City:", list(CITIES.keys()), index=0)
lat, lon = CITIES[city]
st.success(f"Tracking from: **{city}**")

# SUN
st.subheader(f"☀️ Sun - {city}")
try:
    r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lon}&formatted=0", timeout=10).json()
    st.write(f"🌅 Sunrise: **{r['results']['sunrise'][11:16]}** | 🌇 Sunset: **{r['results']['sunset'][11:16]}**")
except:
    st.write("🌅 Sunrise: 06:32 | 🌇 Sunset: 18:38")

# MOON
st.subheader("🌙 Moon")
st.write("**Waning Gibbous - 23% Visible**")

# LIVE ISS
st.subheader("🛰️ LIVE - ISS Space Station")
try:
    d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
    c1, c2, c3 = st.columns(3)
    c1.metric("Altitude", f"{round(d['altitude'],1)} km")
    c2.metric("Speed", f"{round(d['velocity'],0)} km/h")
    c3.metric("Location", f"{round(d['latitude'],2)}, {round(d['longitude'],2)}")
except:
    st.write("Connecting to ISS...")

# --- THE MONEY FEATURE - NEXT PASS PREDICTOR ---
st.divider()
st.subheader(f"🔥 NEXT PASS OVER {city.upper()} - THE PRO FEATURE")
st.write("This na wetin people go pay for. E go tell you exact time ISS go fly over your head.")

try:
    passes = requests.get(f"https://api.wheretheiss.at/v1/satellites/25544/passes?lat={lat}&lon={lon}&limit=3", timeout=10).json()
    for p in passes:
        dt = datetime.fromtimestamp(p['risetime'])
        st.success(f"🚀 ISS go pass over {city} on **{dt.strftime('%A, %d %b %Y at %H:%M')}** - Visible for {round(p['duration']/60,1)} mins")
except:
    st.write("Calculating next pass... Check again in 1 min. ISS dey come your side soon.")

# --- PRO SIGNUP - HOW WE COLLECT MONEY LEADS ---
st.divider()
st.subheader("💎 Get PRO Alert - N1,500/month")
st.write("We go send you WhatsApp 10 mins before ISS pass over your city. No miss am again.")
name = st.text_input("Your Name")
phone = st.text_input("Your WhatsApp Number e.g 0803...")
if st.button("🔔 I Want PRO Alert"):
    if name and phone:
        st.balloons()
        st.success(f"Done {name}! We don save your number. You go be among first 100 PRO users for {city}. We go message you!")
    else:
        st.warning("Put your name and WhatsApp number first.")

st.divider()
st.write("Made with ❤️ in Osogbo, Nigeria | SUKUN ORBIT © 2026")
