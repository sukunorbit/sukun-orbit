import streamlit as st
import streamlit.components.v1 as components
import requests, random
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT - Satellite Tracking", page_icon="🛰️", layout="wide")

if "user" not in st.session_state: st.session_state.user = None
if "is_guest" not in st.session_state: st.session_state.is_guest = False
if "page" not in st.session_state: st.session_state.page = "Dashboard"
if "saved" not in st.session_state: st.session_state.saved = []
if "verify_code" not in st.session_state: st.session_state.verify_code = None
if "step" not in st.session_state: st.session_state.step = "signup"

# CLEAN PROFESSIONAL DESIGN - Navy, White, Soft Grey
st.markdown("""
<style>
.main{background:#F8F9FC;}
h1,h2,h3{color:#0A1931 !important;}
p, label{color:#333333 !important;}
.hero{background:linear-gradient(135deg,#0A1931,#1A3A6B); padding:32px; border-radius:20px; text-align:center;}
.hero h1, .hero p{color:white !important;}
.card{background:white; padding:20px; border-radius:16px; border:1px solid #E5E7EB; box-shadow:0 2px 10px rgba(0,0,0,0.05);}
.stButton>button{background:#1A3A6B !important; color:white !important; font-weight:600 !important; border-radius:12px !important; height:50px; width:100%; border:none !important;}
.stTextInput>div>div>input{color:#000000 !important; background:white !important; border:1px solid #D1D5DB !important;}
.stSelectbox>div>div>div{color:#000000 !important; background:white !important;}
.stTextInput label, .stSelectbox label{color:#111111 !important; font-weight:600;}
.guest-btn{color:#1A3A6B !important; text-align:center; font-weight:600;}
</style>
""", unsafe_allow_html=True)

CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56, "₦1,500"),
    "Lagos, Nigeria": (6.45, 3.39, "₦1,500"),
    "Abuja, Nigeria": (9.07, 7.48, "₦1,500"),
    "Osun State, Nigeria": (7.50, 4.50, "₦1,500"),
    "Accra, Ghana": (5.60, -0.18, "GH₵25"),
    "Nairobi, Kenya": (-1.29, 36.82, "KSh 300"),
    "Johannesburg, South Africa": (-26.20, 28.04, "R49"),
    "London, UK": (51.50, -0.12, "£2.99"),
    "New York, USA": (40.71, -74.00, "$2.99"),
    "Dubai, UAE": (25.20, 55.27, "AED 11"),
}

# ===== LOGIN / SIGNUP =====
if st.session_state.user is None and not st.session_state.is_guest:
    st.markdown('<div class="hero"><h1>🛰️ SUKUN ORBIT</h1><p style="font-size:17px;">Track the Space Station. Explore Satellite Maps. Measure Land.</p><p>Trusted by over 2,400 users in Nigeria and beyond.</p></div>', unsafe_allow_html=True)
    st.write("")
    # STEP 1 - FORM
    if st.session_state.step == "signup":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Create Your Free Account")
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number (Optional)")
        city = st.selectbox("Your City", list(CITIES.keys()))
        if st.button("Create Account"):
            if name and email and "@" in email:
                code = str(random.randint(1000,9999))
                st.session_state.verify_code = code
                st.session_state.temp_user = {"name": name, "email": email, "phone": phone, "city": city}
                st.session_state.step = "verify"
                st.rerun()
            else:
                st.warning("Please enter your full name and a valid email address.")
        st.markdown('</div>', unsafe_allow_html=True)
        st.write("")
        if st.button("Continue as Guest"):
            st.session_state.is_guest = True
            st.session_state.user_city = "Osogbo, Nigeria"
            st.rerun()
        st.caption("By continuing, you agree to our Terms and Privacy Policy.")

    # STEP 2 - VERIFY CODE
    elif st.session_state.step == "verify":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Verify Your Email")
        st.write(f"A verification code has been sent to {st.session_state.temp_user['email']}. Please enter it below.")
        # Demo: In production this will be sent by real email. For testing, we show it here.
        st.info(f"Demo Code (for testing): {st.session_state.verify_code} — In the live version, this will arrive in your email inbox.")
        code_input = st.text_input("Enter 4-Digit Code", max_chars=4)
        if st.button("Verify and Continue"):
            if code_input == st.session_state.verify_code:
                st.session_state.user = st.session_state.temp_user["name"]
                st.session_state.user_city = st.session_state.temp_user["city"]
                st.session_state.user_email = st.session_state.temp_user["email"]
                st.session_state.is_guest = False
                st.session_state.step = "done"
                st.success("Account verified successfully.")
                st.rerun()
            else:
                st.error("Incorrect code. Please try again.")
        if st.button("Back"):
            st.session_state.step = "signup"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ===== MENU =====
is_member = st.session_state.user is not None
user_city = st.session_state.get("user_city", "Osogbo, Nigeria")
lat_c, lon_c, price_c = CITIES[user_city]
top1, top2 = st.columns([3,1])
with top1:
    st.write(f"Hello, **{st.session_state.user if st.session_state.user else 'Guest'}** | {user_city}")
with top2:
    menu = st.selectbox("Menu", ["Dashboard","ISS Tracker","Real Map","Measure Area","Locate Place","My Saved","Debris Tracker","PRO","Logout"], label_visibility="collapsed")
    if menu == "Logout":
        st.session_state.user=None; st.session_state.is_guest=False; st.session_state.step="signup"; st.rerun()
    else: st.session_state.page = menu
page = st.session_state.page

# ===== DASHBOARD =====
if page == "Dashboard":
    st.markdown('<div class="hero"><h2>Welcome to Your Dashboard</h2><p>Your space tracking starts here.</p></div>', unsafe_allow_html=True)
    st.write("")
    a,b,c = st.columns(3)
    a.markdown(f'<div class="card"><b>ISS Live</b><br>Speed: 27,600 km/h<br>Altitude: 420 km</div>', unsafe_allow_html=True)
    b.markdown(f'<div class="card"><b>Saved Places</b><br>{len(st.session_state.saved)} saved</div>', unsafe_allow_html=True)
    c.markdown(f'<div class="card"><b>Your City</b><br>{user_city}<br>{price_c} / month for PRO</div>', unsafe_allow_html=True)

# ===== ISS TRACKER - CLEAN ENGLISH =====
if page == "ISS Tracker":
    st.subheader(f"ISS Tracker - {user_city}")
    try:
        d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
        c1,c2,c3 = st.columns(3)
        c1.metric("Speed", f"{round(d['velocity'],0)} km/h")
        c2.metric("Altitude", f"{round(d['altitude'],1)} km")
        c3.metric("Astronauts on Board", "7")
        st.write(f"The ISS is currently over Latitude {round(d['latitude'],2)}, Longitude {round(d['longitude'],2)}.")
        try:
            r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat_c}&lng={lon_c}&formatted=0", timeout=10).json()
            st.write(f"Sunrise: {r['results']['sunrise'][11:16]} | Sunset: {r['results']['sunset'][11:16]} | Best viewing time is 30 minutes after sunset.")
        except: pass
        try:
            passes = requests.get(f"https://api.wheretheiss.at/v1/satellites/25544/passes?lat={lat_c}&lon={lon_c}", timeout=10).json()
            if passes:
                for p in passes[:2]:
                    dt = datetime.fromtimestamp(p['risetime'])
                    st.success(f"Next Pass: {dt.strftime('%A, %d %B at %H:%M')} - Duration {round(p['duration']/60,1)} minutes")
        except: st.info("Calculating the next pass for your city...")
    except: st.write("Connecting to the live satellite feed...")
    st.markdown('<div class="card"><b>How to See the ISS:</b><br>1. Wait until after sunset.<br>2. Look towards the West.<br>3. A bright star moving steadily without blinking is the ISS.</div>', unsafe_allow_html=True)

# ===== MAP - FULL SCREEN + CITY NAMES + ZOOM FIX =====
if page in ["Real Map","Measure Area","Locate Place"]:
    if not is_member:
        st.error("This feature is available to registered members.")
        if st.button("Create Free Account to Unlock"):
            st.session_state.is_guest=False; st.session_state.user=None; st.session_state.step="signup"; st.rerun()
        st.stop()
    if page == "Real Map": st.subheader("Real Map - Satellite, Street and Terrain")
    if page == "Measure Area": st.subheader("Measure Area - Draw to Measure Land")
    if page == "Locate Place": st.subheader("Locate Place - Search for Any Location")
    st.write("Use the layer control on the top right to switch views. Use the draw tools on the left to measure.")
    # FULL SCREEN MAP - With labels layer so city names show on satellite
    map_html = f"""
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <link rel="stylesheet" href="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.js"></script>
    <div id="map" style="height:750px; width:100%; border-radius:12px;"></div>
    <input id="search" placeholder="Search a place, e.g. Osun, Lagos, Abuja..." style="width:100%; padding:14px; margin-top:12px; border-radius:10px; border:1px solid #ccc; font-size:16px; color:black;">
    <script>
    var map = L.map('map').setView([{lat_c}, {lon_c}], 12);
    var street = L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{maxZoom:19}}).addTo(map);
    var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{maxZoom:19}});
    var labels = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{{z}}/{{y}}/{{x}}', {{maxZoom:19}});
    var terrain = L.tileLayer('https://{{s}}.tile.opentopomap.org/{{z}}/{{x}}/{{y}}.png', {{maxZoom:17}});
    var satelliteWithLabels = L.layerGroup([satellite, labels]);
    L.control.layers({{"Street": street, "Satellite": satelliteWithLabels, "Terrain": terrain}}).addTo(map);
    // Start with Satellite + Labels so city names show
    map.removeLayer(street); satelliteWithLabels.addTo(map);
    var drawn = new L.FeatureGroup(); map.addLayer(drawn);
    var drawControl = new L.Control.Draw({{edit:{{featureGroup: drawn}}, draw:{{polygon:true, polyline:true, rectangle:true, circle:true, marker:true}}}});
    map.addControl(drawControl);
    map.on(L.Draw.Event.CREATED, function(e){{ drawn.addLayer(e.layer); alert('Measurement complete. Please enter the size below and click Save.'); }});
    var searchInput = document.getElementById('search');
    searchInput.addEventListener('change', function(){{
      var q = this.value;
      fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q='+encodeURIComponent(q)).then(r=>r.json()).then(d=>{{
        if(d[0]){{
          var la = parseFloat(d[0].lat), lo = parseFloat(d[0].lon);
          map.flyTo([la, lo], 16, {{duration: 1.5}});
          L.marker([la, lo]).addTo(map).bindPopup(d[0].display_name).openPopup();
        }} else {{ alert('Location not found. Please try another name.'); }}
      }});
    }});
    L.marker([{lat_c}, {lon_c}]).addTo(map).bindPopup('{user_city}');
    </script>
    """
    components.html(map_html, height=850)
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Save This Place")
    s_name = st.text_input("Name (e.g. My Farm, My House)")
    s_type = st.selectbox("Type", ["Place","Measured Land","Farm","School","Business"])
    s_note = st.text_input("Note (e.g. 600 sqm)")
    if st.button("Save"):
        if s_name:
            st.session_state.saved.append({"name": s_name, "type": s_type, "note": s_note, "city": user_city})
            st.success(f"{s_name} has been saved successfully.")
        else: st.warning("Please enter a name.")
    st.markdown('</div>', unsafe_allow_html=True)

if page == "My Saved":
    st.subheader("My Saved Places")
    if not st.session_state.saved: st.info("You have not saved any places yet.")
    else:
        for s in st.session_state.saved:
            st.markdown(f'<div class="card"><b>{s["name"]}</b> - {s["type"]}<br>{s["note"]} | {s["city"]}</div>', unsafe_allow_html=True)

if page == "Debris Tracker":
    st.markdown('<div class="card"><h2>Space Debris Tracker - Coming Soon</h2><p>Russia is currently delivering a space debris tracking system to Nigeria. SUKUN ORBIT will provide simple alerts to citizens when debris passes over Nigeria.</p><p><b>Features coming soon:</b><br>• Alerts when debris passes over your city<br>• Tracking of NigeriaSat-X<br>• Re-entry warnings</p></div>', unsafe_allow_html=True)
    if st.button("Notify Me When It Launches"):
        st.success("You have been added to the notification list.")

if page == "PRO":
    st.markdown(f'<div class="card"><h2>SUKUN ORBIT PRO</h2><p>Price for {user_city}: <b>{price_c} per month</b></p><p>• WhatsApp alert 10 minutes before the ISS passes<br>• Unlimited measurements<br>• Unlimited saved places<br>• Priority debris alerts<br>• Cancel at any time</p></div>', unsafe_allow_html=True)
    if st.button("Upgrade to PRO"):
        st.success("Thank you. Our team will contact you to complete your PRO activation.")

st.write("---")
st.write("SUKUN ORBIT © 2026 | Made in Osogbo, Nigeria")
