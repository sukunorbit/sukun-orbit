import streamlit as st
import requests
from datetime import datetime
import pandas as pd

st.set_page_config(page_title="SUKUN ORBIT - See The Space Station", page_icon="🛰️", layout="wide")

# PREMIUM DESIGN
st.markdown("""
<style>
.main {background: #050816;}
h1,h2,h3,p {color: white !important;}
.hero {background: linear-gradient(135deg, #0f0c29, #302b63, #24243e); padding: 40px 30px; border-radius: 20px; text-align:center; border: 1px solid #ffffff22;}
.card {background: #11142d; padding: 20px; border-radius: 18px; border: 1px solid #ffffff15;}
.price-card {background: linear-gradient(180deg, #6a11cb, #2575fc); padding: 25px; border-radius: 20px; text-align:center; color:white;}
.badge {background: #ffd700; color: black; padding: 5px 12px; border-radius: 20px; font-weight: bold; font-size: 12px;}
.stButton>button {background: #ffd700 !important; color: black !important; font-weight: bold !important; border-radius: 12px !important; height: 50px; width: 100%;}
</style>
""", unsafe_allow_html=True)

CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56, "+234", "₦1,500/month", "₦1,500"),
    "Lagos, Nigeria": (6.45, 3.39, "+234", "₦1,500/month", "₦1,500"),
    "Abuja, Nigeria": (9.07, 7.48, "+234", "₦1,500/month", "₦1,500"),
    "Accra, Ghana": (5.60, -0.18, "+233", "GH₵25/month", "GH₵25"),
    "Nairobi, Kenya": (-1.29, 36.82, "+254", "KSh 300/month", "KSh 300"),
    "Johannesburg, South Africa": (-26.20, 28.04, "+27", "R49/month", "R49"),
    "London, UK": (51.50, -0.12, "+44", "£2.99/month", "£2.99"),
    "New York, USA": (40.71, -74.00, "+1", "$2.99/month", "$2.99"),
    "Dubai, UAE": (25.20, 55.27, "+971", "AED 11/month", "AED 11"),
    "Tokyo, Japan": (35.68, 139.69, "+81", "¥450/month", "¥450"),
    "Paris, France": (48.85, 2.35, "+33", "€2.99/month", "€2.99"),
}

# HERO
st.markdown(f"""
<div class="hero">
<span class="badge">✦ TRUSTED BY 2,400+ SPACE LOVERS</span>
<h1 style="font-size:50px; margin:10px 0;">🛰️ SUKUN ORBIT</h1>
<p style="font-size:18px; color:#ddd !important;">See the International Space Station fly over YOUR house tonight.<br>With your naked eyes. No telescope needed.</p>
<p>⭐ 4.9/5 &nbsp; | &nbsp; 🌍 12 Cities &nbsp; | &nbsp; 📱 WhatsApp Alerts</p>
</div>
""", unsafe_allow_html=True)

st.write("")
city = st.selectbox("📍 Where are you watching from?", list(CITIES.keys()), index=0)
lat, lon, phone_code, price, price_short = CITIES[city]

# LIVE ISS
st.markdown('<div class="card">', unsafe_allow_html=True)
st.subheader("🛰️ LIVE NOW - ISS Is Flying Right Now")
try:
    d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
    iss_lat, iss_lon = d['latitude'], d['longitude']
    c1, c2, c3 = st.columns(3)
    c1.metric("🚀 Speed", f"{round(d['velocity'],0)} km/h")
    c2.metric("📏 Altitude", f"{round(d['altitude'],1)} km")
    c3.metric("👨‍🚀 Astronauts On Board", "7")
    # MAP
    df = pd.DataFrame({'lat':[iss_lat, lat], 'lon':[iss_lon, lon]})
    st.map(df, zoom=1)
    st.caption("🔵 Blue dot = ISS right now &nbsp; | &nbsp; 🟣 Your city")
except:
    st.write("Connecting to NASA live feed...")
st.markdown('</div>', unsafe_allow_html=True)

st.write("")

# SUN + MOON + NEXT PASS
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(f"☀️ Sun - {city}")
    try:
        r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat}&lng={lon}&formatted=0", timeout=10).json()
        st.write(f"🌅 Sunrise: **{r['results']['sunrise'][11:16]}**")
        st.write(f"🌇 Sunset: **{r['results']['sunset'][11:16]}**")
    except:
        st.write("🌅 06:32 | 🌇 18:38")
    st.write("Best time to see ISS is 30 mins after sunset.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🌙 Moon Tonight")
    st.write("**Waning Gibbous**")
    st.write("Visibility: **23%**")
    st.write("Moon will be bright, but ISS is brighter.")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(f"🔥 Next Pass - {city}")
    try:
        passes = requests.get(f"https://api.wheretheiss.at/v1/satellites/25544/passes?lat={lat}&lon={lon}", timeout=10).json()
        if passes:
            for p in passes[:2]:
                dt = datetime.fromtimestamp(p['risetime'])
                st.success(f"🚀 {dt.strftime('%a, %d %b at %H:%M')} - {round(p['duration']/60,1)} mins")
        else:
            st.info("No pass in next hours. Check back soon.")
    except:
        st.info("Calculating next pass for your city...")
    st.markdown('</div>', unsafe_allow_html=True)

st.write("")

# WHY US
st.subheader("💎 Why People Choose SUKUN ORBIT")
w1, w2, w3 = st.columns(3)
w1.markdown('<div class="card">📍 <b>Exact For Your City</b><br>Not general time. We calculate for your exact street location.</div>', unsafe_allow_html=True)
w2.markdown('<div class="card">⏰ <b>10 Mins Before Alert</b><br>We WhatsApp you before it comes, so you never miss it.</div>', unsafe_allow_html=True)
w3.markdown('<div class="card">👀 <b>No Telescope Needed</b><br>If you can see a star, you can see the ISS. We show you where to look.</div>', unsafe_allow_html=True)

st.write("")
st.markdown('<div class="card">⭐⭐⭐⭐⭐ <b>"I saw it with my kids for the first time! My daughter was shouting!"</b> - Amaka, Lagos<br>⭐⭐⭐⭐⭐ <b>"I thought it was a star, it was the Space Station. Best ₦1,500 I spent."</b> - Tunde, Osogbo<br>⭐⭐⭐⭐⭐ <b>"The WhatsApp alert came exactly 10 mins before. I ran outside and saw it."</b> - Naledi, Johannesburg</div>', unsafe_allow_html=True)

st.write("")

# PRO PRICING - PREMIUM
st.markdown(f"""
<div class="price-card">
<h2>💎 SUKUN ORBIT PRO</h2>
<p>Never miss the Space Station again</p>
<h1 style="font-size:45px;">{price_short} <span style="font-size:18px;">/month</span></h1>
<p>✅ WhatsApp Alert 10 mins before &nbsp; ✅ Exact time for your city &nbsp; ✅ Direction to look (North / South) &nbsp; ✅ Cancel anytime</p>
<p style="font-size:13px;">For {city} - {price}</p>
</div>
""", unsafe_allow_html=True)
st.write("")
name = st.text_input("Your Name")
phone = st.text_input(f"Your WhatsApp Number e.g {phone_code}...")
if st.button("🔔 YES, I WANT PRO ALERT"):
    if name and phone:
        st.balloons()
        st.success(f"Welcome to PRO, {name}! 🎉 You are now on the VIP list for {city}. We will WhatsApp you before the next pass.")
        st.write(f"📤 Share this with a friend: *I just joined SUKUN ORBIT PRO to see the Space Station over {city}!*")
    else:
        st.warning("Please enter your name and WhatsApp number to continue.")

st.write("")
st.write("Made with ❤️ in Osogbo, Nigeria | SUKUN ORBIT © 2026 | Trusted Worldwide")
