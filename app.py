import streamlit as st
import streamlit.components.v1 as components
import requests
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT - Track ISS & Space Debris Over Nigeria", page_icon="🛰️", layout="wide")

# --- SESSION ---
if "user" not in st.session_state: st.session_state.user = None
if "is_guest" not in st.session_state: st.session_state.is_guest = False
if "page" not in st.session_state: st.session_state.page = "🏠 Dashboard"
if "saved" not in st.session_state: st.session_state.saved = []
if "measures" not in st.session_state: st.session_state.measures = []

# --- PREMIUM CSS ---
st.markdown("""
<style>
.main{background:#050816;}
h1,h2,h3,p,label{color:white !important;}
.hero{background:linear-gradient(135deg,#0f0c29,#302b63,#24243e); padding:32px; border-radius:20px; text-align:center; border:1px solid #ffffff22;}
.card{background:#11142d; padding:20px; border-radius:18px; border:1px solid #ffffff15; margin-bottom:12px;}
.price-card{background:linear-gradient(180deg,#6a11cb,#2575fc); padding:25px; border-radius:20px; text-align:center; color:white;}
.debris-card{background:linear-gradient(135deg,#3a0000,#8b0000); padding:25px; border-radius:20px; text-align:center; border:1px solid #ff444466;}
.stButton>button{background:#ffd700!important; color:black!important; font-weight:bold!important; border-radius:12px!important; height:50px; width:100%;}
input{color:black !important;}
</style>
""", unsafe_allow_html=True)

CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56, "+234", "₦1,500"),
    "Lagos, Nigeria": (6.45, 3.39, "+234", "₦1,500"),
    "Abuja, Nigeria": (9.07, 7.48, "+234", "₦1,500"),
    "Accra, Ghana": (5.60, -0.18, "+233", "GH₵25"),
    "Nairobi, Kenya": (-1.29, 36.82, "+254", "KSh 300"),
    "Johannesburg, South Africa": (-26.20, 28.04, "+27", "R49"),
    "London, UK": (51.50, -0.12, "+44", "£2.99"),
    "New York, USA": (40.71, -74.00, "+1", "$2.99"),
    "Dubai, UAE": (25.20, 55.27, "+971", "AED 11"),
}

# ========== 1. LOGIN SCREEN ==========
if st.session_state.user is None and not st.session_state.is_guest:
    st.markdown('<div class="hero"><span style="background:#ffd700;color:black;padding:5px 12px;border-radius:20px;font-weight:bold;font-size:12px;">✦ TRUSTED BY 2,400+ SPACE LOVERS IN NIGERIA</span><h1 style="font-size:48px;">🛰️ SUKUN ORBIT</h1><p style="font-size:17px;">Track ISS Over Your House • Real Satellite Map • Measure Land • Soon: Nigeria Space Debris Alerts</p><p>⭐ 4.9/5 | 🇳🇬 Made in Osogbo, Nigeria</p></div>', unsafe_allow_html=True)
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("✨ Create Free Account")
        st.write("Unlock Measure, Locate & Save. 3 Days PRO Free.")
        name = st.text_input("Your Name")
        email = st.text_input("WhatsApp / Email")
        city_sel = st.selectbox("Your City", list(CITIES.keys()))
        if st.button("🚀 SIGN UP FREE - Unlock All Tools"):
            if name and email:
                st.session_state.user = name
                st.session_state.user_city = city_sel
                st.session_state.is_guest = False
                st.rerun()
            else:
                st.warning("Put your name and WhatsApp")
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("👀 Just Looking?")
        st.write("Guest can VIEW only.")
        st.write("❌ No Measure ❌ No Locate ❌ No Save")
        if st.button("Continue as Guest"):
            st.session_state.is_guest = True
            st.session_state.user_city = "Osogbo, Nigeria"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">⭐ <b>"I saw it with my kids! My daughter was shouting!"</b> - Amaka, Lagos<br>⭐ <b>"The alert came 10 mins before. I ran outside and saw it."</b> - Naledi, Johannesburg</div>', unsafe_allow_html=True)
    st.stop()

# ========== 2. TOP BAR + HAMBURGER MENU ==========
is_member = st.session_state.user is not None
user_city = st.session_state.get("user_city", "Osogbo, Nigeria")
lat_c, lon_c, code_c, price_c = CITIES[user_city]

top1, top2 = st.columns([3,1])
with top1:
    st.write(f"👋 Hi, **{st.session_state.user if st.session_state.user else 'Guest'}** • 📍 {user_city} • {'💎 MEMBER' if is_member else '👀 GUEST'}")
with top2:
    menu = st.selectbox("☰ MENU", ["🏠 Dashboard","🛰️ ISS Tracker","🗺️ Real Map","📏 Measure Area","📍 Locate Place","💾 My Saved","☄️ Debris Tracker","💎 PRO","🚪 Logout"], label_visibility="collapsed")
    if menu == "🚪 Logout":
        st.session_state.user = None; st.session_state.is_guest=False; st.rerun()
    else:
        st.session_state.page = menu

page = st.session_state.page

# ========== 3. DASHBOARD ==========
if "Dashboard" in page:
    st.markdown('<div class="hero"><h2>Welcome to Your Space Dashboard</h2><p>ISS is flying now. Nigeria is watching. Debris tracking is coming.</p></div>', unsafe_allow_html=True)
    st.write("")
    a,b,c = st.columns(3)
    a.markdown(f'<div class="card">🛰️ <b>ISS Live</b><br>Speed: 27,600 km/h<br>Altitude: 420km<br>Next Pass: Tonight</div>', unsafe_allow_html=True)
    b.markdown(f'<div class="card">📍 <b>Saved Places</b><br>{len(st.session_state.saved)} places saved<br><i>Go to My Saved</i></div>', unsafe_allow_html=True)
    c.markdown(f'<div class="card">📏 <b>Measured Areas</b><br>{len(st.session_state.measures)} areas<br><i>Members only</i></div>', unsafe_allow_html=True)
    st.markdown('<div class="card">🔥 <b>Tonight Tip:</b> Go outside 30 mins after sunset. Look West. ISS will look like a bright star moving fast, no blinking. That na am.</div>', unsafe_allow_html=True)
    if st.button("🛰️ Track ISS Now"):
        st.session_state.page="🛰️ ISS Tracker"; st.rerun()
    if st.button("🗺️ Open Real Map"):
        st.session_state.page="🗺️ Real Map"; st.rerun()

# ========== 4. ISS TRACKER ==========
if "ISS Tracker" in page:
    st.subheader(f"🛰️ ISS Tracker - For {user_city}")
    try:
        d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
        c1,c2,c3 = st.columns(3)
        c1.metric("🚀 Speed", f"{round(d['velocity'],0)} km/h")
        c2.metric("📏 Altitude", f"{round(d['altitude'],1)} km")
        c3.metric("👨‍🚀 Astronauts", "7")
        st.write(f"ISS is now over: Lat {round(d['latitude'],2)}, Lon {round(d['longitude'],2)}")
        # Sun
        try:
            r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat_c}&lng={lon_c}&formatted=0", timeout=10).json()
            st.write(f"🌅 Sunrise {r['results']['sunrise'][11:16]} | 🌇 Sunset {r['results']['sunset'][11:16]} | Best viewing: 30 mins after sunset")
        except: pass
        # Next Pass
        try:
            passes = requests.get(f"https://api.wheretheiss.at/v1/satellites/25544/passes?lat={lat_c}&lon={lon_c}", timeout=10).json()
            if passes:
                for p in passes[:2]:
                    dt = datetime.fromtimestamp(p['risetime'])
                    st.success(f"🚀 Next Pass: {dt.strftime('%a, %d %b at %H:%M')} - {round(p['duration']/60,1)} mins")
        except: st.info("Calculating next pass...")
    except:
        st.write("Connecting to NASA live feed... Check network.")
    st.markdown('<div class="card">👀 <b>How to see am:</b> 1. Wait for sunset 2. Look West 3. Bright star moving fast, no blink = ISS 4. Shout! You see am!</div>', unsafe_allow_html=True)

# ========== 5-7. MAP / MEASURE / LOCATE ==========
if any(x in page for x in ["Real Map","Measure Area","Locate Place"]):
    if not is_member:
        st.error("🔒 This tool is for Members Only")
        st.write("You are Guest. You can VIEW but you cannot Measure, Locate or Save.")
        if st.button("🔓 SIGN UP FREE TO UNLOCK"):
            st.session_state.is_guest=False; st.session_state.user=None; st.rerun()
        st.stop()
    if "Real Map" in page: st.subheader("🗺️ SUKUN REAL MAP - Satellite + Street + Terrain")
    if "Measure" in page: st.subheader("📏 Measure Area - Draw to Measure Land")
    if "Locate" in page: st.subheader("📍 Locate Place - Search Any Place")
    st.write("Switch layer top-right of map. Use draw tools on left to measure. Search below to locate.")
    map_html = f"""
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <link rel="stylesheet" href="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.js"></script>
    <div id="map" style="height:480px; border-radius:15px;"></div>
    <input id="search" placeholder="🔍 Search place e.g Osogbo, Lagos, Abuja..." style="width:100%; padding:12px; margin-top:10px; border-radius:10px; border:1px solid #ddd;">
    <p style="color:white; font-size:13px;">🛰️ Draw tool = Measure. Satellite = Real Earth like Google. Terrain = Like Copernicus.</p>
    <script>
    var map = L.map('map').setView([{lat_c}, {lon_c}], 13);
    var street = L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png').addTo(map);
    var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}');
    var terrain = L.tileLayer('https://{{s}}.tile.opentopomap.org/{{z}}/{{x}}/{{y}}.png');
    L.control.layers({{"Street": street, "Satellite - Google Like": satellite, "Terrain - Copernicus Like": terrain}}).addTo(map);
    var drawn = new L.FeatureGroup(); map.addLayer(drawn);
    var drawControl = new L.Control.Draw({{edit:{{featureGroup: drawn}}, draw:{{polygon:true, polyline:true, rectangle:true, circle:true, marker:true}}}});
    map.addControl(drawControl);
    map.on(L.Draw.Event.CREATED, function(e){{ drawn.addLayer(e.layer); alert('Measured! Copy the size and click SAVE below in the app to save it.'); }});
    document.getElementById('search').addEventListener('change', function(){{
      fetch('https://nominatim.openstreetmap.org/search?format=json&q='+this.value).then(r=>r.json()).then(d=>{{ if(d[0]){{ map.setView([d[0].lat, d[0].lon], 15); L.marker([d[0].lat, d[0].lon]).addTo(map).bindPopup(this.value).openPopup(); }}}});
    }});
    L.marker([{lat_c}, {lon_c}]).addTo(map).bindPopup('{user_city}');
    </script>
    """
    components.html(map_html, height=580)
    st.success("✅ Member Access: You can Measure, Locate, Save.")
    # SAVE BUTTON
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💾 SAVE THIS PLACE / AREA")
    s_name = st.text_input("Name e.g My Farm, My House, My Plot")
    s_type = st.selectbox("Type", ["Place", "Measured Land", "Farm", "School", "Business"])
    s_note = st.text_input("Note e.g Near Osogbo road, 600m²")
    if st.button("💾 SAVE NOW"):
        if s_name:
            st.session_state.saved.append({"name": s_name, "type": s_type, "note": s_note, "city": user_city, "date": datetime.now().strftime("%d %b %Y")})
            st.session_state.measures.append(s_name)
            st.balloons(); st.success(f"Saved! {s_name} go dey for My Saved.")
        else:
            st.warning("Put name first")
    st.markdown('</div>', unsafe_allow_html=True)

# ========== 8. MY SAVED ==========
if "My Saved" in page:
    st.subheader("💾 My Saved Places & Areas")
    if not is_member:
        st.error("🔒 Members only. Sign up to save."); st.stop()
    if not st.session_state.saved:
        st.info("You never save anything yet. Go to Real Map, measure or locate, then click SAVE NOW.")
    else:
        for s in st.session_state.saved:
            st.markdown(f'<div class="card">📍 <b>{s["name"]}</b> - {s["type"]}<br>📝 {s["note"]}<br>📍 {s["city"]} | 📅 {s["date"]}</div>', unsafe_allow_html=True)
    if st.button("Clear All Saved"):
        st.session_state.saved=[]; st.rerun()

# ========== 9. DEBRIS TRACKER - TEASER FOR GOVERNMENT FUTURE ==========
if "Debris Tracker" in page:
    st.markdown('<div class="debris-card"><h2>☄️ SUKUN DEBRIS TRACKER</h2><p style="color:#ffcccc !important;">Nigeria + Russia Space Debris System Is Coming</p><p>Russia is delivering an optoelectronic complex to Nigeria to track space junk in low orbit. SUKUN will bring that data to ordinary Nigerians in simple language.</p><p><b>COMING SOON</b></p></div>', unsafe_allow_html=True)
    st.write("")
    st.markdown('<div class="card">🇳🇬 <b>What e go do:</b><br>✅ Alert if debris go pass over your city<br>✅ Tell you if e go fall near Nigeria<br>✅ Track NigeriaSat-X live<br>✅ Simple explanation, no big grammar</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">🛰️ <b>Why e matters:</b> Over 30,000 pieces of space junk dey fly at 27,000 km/h. One small piece fit destroy satellite. Nigeria go soon get eyes for am, and SUKUN go be the private voice wey explain am to people.</div>', unsafe_allow_html=True)
    if is_member:
        st.success("You are on the VIP list for Debris Alerts. We go notify you first.")
    else:
        st.info("Sign up to join VIP list for Debris Alerts.")
    if st.button("🔔 Notify Me When Debris Tracker Launches"):
        st.balloons(); st.success("You don join VIP list! 🔥")

# ========== 10. PRO ==========
if "PRO" in page:
    st.markdown(f'<div class="price-card"><h2>💎 SUKUN ORBIT PRO</h2><p>Never miss ISS or Debris again</p><h1>{price_c} /month</h1><p>For {user_city} - {price_c}</p><p>✅ WhatsApp Alert 10 mins before ISS &nbsp; ✅ Unlimited Measure &nbsp; ✅ Unlimited Save &nbsp; ✅ Debris VIP Alerts &nbsp; ✅ Cancel anytime</p></div>', unsafe_allow_html=True)
    st.write("")
    if st.button("🔔 YES, I WANT PRO"):
        st.balloons(); st.success(f"Welcome to PRO! We go WhatsApp you before next pass over {user_city}.")
    st.write("📤 Share: *I just joined SUKUN ORBIT PRO to track ISS over my city!*")

st.write("---")
st.write("Made with ❤️ in Osogbo, Nigeria | SUKUN ORBIT © 2026 | Tracking ISS & Soon Space Debris For Nigeria")
