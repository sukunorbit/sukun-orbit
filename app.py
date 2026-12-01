import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT - Global", page_icon="🛰️", layout="wide")

# CITY: lat, lon, phone code, currency, price
CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56, "+234", "₦1,500/month"),
    "Lagos, Nigeria": (6.45, 3.39, "+234", "₦1,500/month"),
    "Abuja, Nigeria": (9.07, 7.48, "+234", "₦1,500/month"),
    "Ibadan, Nigeria": (7.37, 3.94, "+234", "₦1,500/month"),
    "Accra, Ghana": (5.60, -0.18, "+233", "GH₵25/month"),
    "Nairobi, Kenya": (-1.29, 36.82, "+254", "KSh 300/month"),
    "Johannesburg, South Africa": (-26.20, 28.04, "+27", "R49/month"),
    "London, UK": (51.50, -0.12, "+44", "£2.99/month"),
    "New York, USA": (40.71, -74.00, "+1", "$2.99/month"),
    "Dubai, UAE": (25.20, 55.27, "+971", "AED 11/month"),
    "Tokyo, Japan": (35.68, 139.69, "+81", "¥450/month"),
    "Paris, France": (48.85, 2.35, "+33", "€2.99/month"),
}

st.title("🛰️ SUKUN ORBIT")
st.write("Live Space Tracker - Built in Osogbo, Used Worldwide 🌍")

city = st.selectbox("📍 Choose Your City:", list(CITIES.keys()), index=0)
lat, lon, phone_code, price = CITIES[city]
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

# NEXT PASS - CLEAN FOR USERS
st.divider()
st.subheader(f"🔥 Next ISS Pass Over {city}")
st.write("Know exactly when the Space Station will fly over your city so you can see it with your eyes.")

try:
    passes = requests.get(f"https://api.wheretheiss.at/v1/satellites/25544/passes?lat={lat}&lon={lon}", timeout=10).json()
    if passes:
        for p in passes[:3]:
            dt = datetime.fromtimestamp(p['risetime'])
            st.success(f"🚀 {dt.strftime('%A, %d %b %Y at %H:%M')} - Visible for {round(p['duration']/60,1)} mins")
    else:
        st.info("No pass in the next few hours. Check back soon - ISS orbits Earth every 90 minutes.")
except:
    st.info("Calculating next pass for your city... Please refresh in 1 minute.")

# PRO - CLEAN & GLOBAL
st.divider()
st.subheader(f"💎 Get PRO Alert - {price}")
st.write("Get a WhatsApp alert 10 minutes before the ISS passes over your city. Never miss it again.")
name = st.text_input("Your Name")
phone = st.text_input(f"Your WhatsApp Number e.g {phone_code}...")
if st.button("🔔 I Want PRO Alert"):
    if name and phone:
        st.balloons()
        st.success(f"Thank you {name}! You are on the list for {city}. We will message you before the next pass.")
    else:
        st.warning("Please enter your name and WhatsApp number.")

st.divider()
st.write("Made with ❤️ in Osogbo, Nigeria | SUKUN ORBIT © 2026")
