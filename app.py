import streamlit as st
import streamlit.components.v1 as components
import requests
from datetime import datetime

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")

if "user" not in st.session_state: st.session_state.user = None
if "is_guest" not in st.session_state: st.session_state.is_guest = False
if "page" not in st.session_state: st.session_state.page = "Dashboard"
if "saved" not in st.session_state: st.session_state.saved = []

CITIES = {
    "Osogbo, Nigeria": (7.77, 4.56, "₦1,500"),
    "Lagos, Nigeria": (6.45, 3.39, "₦1,500"),
    "Abuja, Nigeria": (9.07, 7.48, "₦1,500"),
    "Ibadan, Nigeria": (7.38, 3.90, "₦1,500"),
    "Port Harcourt, Nigeria": (4.77, 7.01, "₦1,500"),
    "Kano, Nigeria": (12.00, 8.52, "₦1,500"),
    "Accra, Ghana": (5.60, -0.18, "GH₵25"),
    "Nairobi, Kenya": (-1.29, 36.82, "KSh 300"),
    "Johannesburg, South Africa": (-26.20, 28.04, "R49"),
    "London, UK": (51.50, -0.12, "£2.99"),
    "New York, USA": (40.71, -74.00, "$2.99"),
    "Dubai, UAE": (25.20, 55.27, "AED 11"),
}

if st.session_state.user is None and not st.session_state.is_guest:
    st.title("🛰️ SUKUN ORBIT")
    st.write("Track the Space Station. Explore Satellite Maps. Measure Land.")
    st.write("---")
    st.subheader("Create Your Free Account")
    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    phone = st.text_input("Phone Number (Optional)")
    city = st.selectbox("Your City", list(CITIES.keys()))
    st.info("TEST CODE: Use 1234 to verify. In the live version, a real code will be sent to your email.")
    code = st.text_input("Enter Verification Code", max_chars=4)
    if st.button("Create Account"):
        if name and email and code == "1234":
            st.session_state.user = name
            st.session_state.user_city = city
            st.rerun()
        elif code != "1234":
            st.error("Code is incorrect. For testing, use 1234.")
        else:
            st.warning("Please enter your name and email.")
    if st.button("Continue as Guest"):
        st.session_state.is_guest = True
        st.session_state.user_city = "Osogbo, Nigeria"
        st.rerun()
    st.stop()

is_member = st.session_state.user is not None
user_city = st.session_state.get("user_city", "Osogbo, Nigeria")
lat_c, lon_c, price_c = CITIES.get(user_city, (7.77, 4.56, "₦1,500"))

st.write(f"Hello, **{st.session_state.user if st.session_state.user else 'Guest'}** | {user_city}")
menu = st.selectbox("Menu", ["Dashboard","ISS Tracker","Real Map","My Saved","Debris Tracker","PRO","Logout"], label_visibility="collapsed")
if menu == "Logout":
    st.session_state.user = None
    st.session_state.is_guest = False
    st.rerun()
else:
    st.session_state.page = menu
page = st.session_state.page

if page == "Dashboard":
    st.header("Welcome to Your Dashboard")
    st.write("Your space tracking starts here.")
    st.metric("ISS Speed", "27,600 km/h")
    st.metric("ISS Altitude", "420 km")
    st.write(f"Saved Places: {len(st.session_state.saved)}")
    st.write(f"Your City: {user_city}")

if page == "ISS Tracker":
    st.header(f"ISS Tracker - {user_city}")
    try:
        d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
        st.metric("Speed", f"{round(d['velocity'],0)} km/h")
        st.metric("Altitude", f"{round(d['altitude'],1)} km")
        st.write(f"The ISS is currently over Latitude {round(d['latitude'],2)}, Longitude {round(d['longitude'],2)}.")
        try:
            r = requests.get(f"https://api.sunrise-sunset.org/json?lat={lat_c}&lng={lon_c}&formatted=0", timeout=10).json()
            st.write(f"Sunrise: {r['results']['sunrise'][11:16]} | Sunset: {r['results']['sunset'][11:16]}")
        except:
            pass
    except:
        st.write("Connecting to the live satellite feed...")
    st.info("How to see the ISS: Wait until after sunset. Look towards the West. A bright star moving steadily without blinking is the ISS.")

if page == "Real Map":
    if not is_member:
        st.error("This feature is for registered members.")
        if st.button("Create Free Account to Unlock"):
            st.session_state.is_guest = False
            st.session_state.user = None
            st.rerun()
        st.stop()
    st.header("Real Map")
    st.write("Use the layer control on the top right to switch between Street and Satellite. Use the draw tools on the left to measure.")
    st.info("✅ FIXED: Drawings now stay. Zoom now goes to 22 without blank. Click anywhere to see place name.")
    map_html = f"""
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <link rel="stylesheet" href="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.js"></script>
    <style>
      #map {{ height: 620px; width: 100%; border-radius: 12px; }}
      #place-box {{ background: #eef6ff; padding: 12px; border-radius: 8px; margin-top: 10px; font-size: 15px; font-weight: 600; }}
      .leaflet-control-zoom a {{ width: 44px !important; height: 44px !important; line-height: 44px !important; font-size: 24px !important; }}
      .zoom-btn {{ padding: 12px 16px; background: #1A3A6B; color: white; border: none; border-radius: 8px; font-size: 16px; margin: 4px; }}
    </style>
    <div id="map"></div>
    <div id="place-box">📍 Click on the map or press My Location to see the place name here</div>
    <div style="margin-top:10px; text-align:center;">
      <button class="zoom-btn" onclick="zoomIn()">+ Zoom In</button>
      <button class="zoom-btn" onclick="zoomOut()">- Zoom Out</button>
      <button class="zoom-btn" onclick="goHome()">My City</button>
      <button class="zoom-btn" onclick="findMe()">My Location</button>
    </div>
    <input id="search" placeholder="Search any place in the world..." style="width:100%; padding:14px; margin-top:10px; border:1px solid #ccc; border-radius:8px; font-size:16px;">
    <p style="font-size:13px; color:#555;">Tip: Use Street view to see city names clearly. Use Satellite view to see real houses and land.</p>
    <script>
    var homeLat = {lat_c};
    var homeLon = {lon_c};
    var map = L.map('map', {{ zoomControl: true, scrollWheelZoom: true, doubleClickZoom: true, touchZoom: true, tap: true, maxZoom: 22 }}).setView([homeLat, homeLon], 12);
    var street = L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{maxZoom: 22, maxNativeZoom: 19}}).addTo(map);
    var sat = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}', {{maxZoom: 22, maxNativeZoom: 19}});
    var labels = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{{z}}/{{y}}/{{x}}', {{maxZoom: 22, maxNativeZoom: 19}});
    var transport = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Transportation/MapServer/tile/{{z}}/{{y}}/{{x}}', {{maxZoom: 22, maxNativeZoom: 19}});
    var satWithLabels = L.layerGroup([sat, labels, transport]);
    L.control.layers({{"Street - Shows City Names": street, "Satellite - Real Houses": satWithLabels}}).addTo(map);
    var drawn = new L.FeatureGroup(); map.addLayer(drawn);
    var drawControl = new L.Control.Draw({{edit:{{featureGroup: drawn}}, draw:{{polygon:true, polyline:true, rectangle:true, circle:true, marker:true}}}});
    map.addControl(drawControl);

    // --- FIX 1: THIS WAS MISSING - This makes your rectangle STAY ---
    map.on(L.Draw.Event.CREATED, function(e) {{
        var layer = e.layer;
        drawn.addLayer(layer);
        // Show area if it's a shape
        try {{
            if (layer.getLatLngs) {{
                var latlngs = layer.getLatLngs()[0];
                var area = L.GeometryUtil.geodesicArea(latlngs);
                var areaText = area > 10000 ? (area/10000).toFixed(2) + " hectares" : Math.round(area) + " sqm";
                layer.bindPopup("<b>Area:</b> " + areaText).openPopup();
                document.getElementById('place-box').innerHTML = "📐 You drew a place - Area: " + areaText + " - Copy it to save below!";
            }}
        }} catch(err) {{}}
    }});

    // --- Helper: Get real place name from coordinates ---
    function showPlaceName(la, lo, marker) {{
        document.getElementById('place-box').innerHTML = "📍 Loading place name...";
        fetch('https://nominatim.openstreetmap.org/reverse?format=json&lat=' + la + '&lon=' + lo + '&zoom=18&addressdetails=1')
        .then(r=>r.json()).then(d=>{{
            var name = d.display_name || ("Lat " + la.toFixed(5) + ", Lon " + lo.toFixed(5));
            document.getElementById('place-box').innerHTML = "📍 You are at: <br>" + name;
            if (marker) {{ marker.bindPopup(name).openPopup(); }}
        }}).catch(()=>{{
            document.getElementById('place-box').innerHTML = "📍 Location: Lat " + la.toFixed(5) + ", Lon " + lo.toFixed(5);
        }});
    }}

    // --- FIX 3: Click anywhere shows PLACE NAME ---
    map.on('click', function(e) {{
        var la = e.latlng.lat, lo = e.latlng.lng;
        var m = L.marker([la, lo]).addTo(map);
        showPlaceName(la, lo, m);
    }});

    function zoomIn(){{ map.zoomIn(); }}
    function zoomOut(){{ map.zoomOut(); }}
    function goHome(){{ map.flyTo([homeLat, homeLon], 13, {{duration:1.2}}); }}
    function findMe(){{
      if(navigator.geolocation){{
        navigator.geolocation.getCurrentPosition(function(pos){{
          var la = pos.coords.latitude, lo = pos.coords.longitude;
          map.flyTo([la, lo], 18, {{duration:1.2}});
          var mk = L.marker([la, lo]).addTo(map);
          showPlaceName(la, lo, mk);
        }}, function(){{ alert('Please allow location permission to find you.'); }});
      }}
    }}
    function doSearch(q){{
      fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q='+encodeURIComponent(q)).then(r=>r.json()).then(d=>{{
        if(d[0]){{ map.flyTo([parseFloat(d[0].lat), parseFloat(d[0].lon)], 15, {{duration:1.2}}); var mk2 = L.marker([d[0].lat, d[0].lon]).addTo(map); showPlaceName(d[0].lat, d[0].lon, mk2); }}
        else {{ alert('Not found. Please try another name.'); }}
      }});
    }}
    document.getElementById('search').addEventListener('change', function(){{ doSearch(this.value); }});
    L.marker([homeLat, homeLon]).addTo(map).bindPopup('{user_city}');
    </script>
    """
    components.html(map_html, height=820)
    st.subheader("Save This Place")
    s_name = st.text_input("Name (e.g. My Farm, My House)")
    s_note = st.text_input("Note (e.g. 600 sqm)")
    if st.button("Save"):
        if s_name:
            st.session_state.saved.append({"name": s_name, "note": s_note, "city": user_city})
            st.success(f"{s_name} saved.")
        else:
            st.warning("Please enter a name.")

if page == "My Saved":
    st.header("My Saved Places")
    if not st.session_state.saved:
        st.info("You have not saved any places yet.")
    else:
        for s in st.session_state.saved:
            st.write(f"**{s['name']}** - {s['note']} | {s['city']}")

if page == "Debris Tracker":
    st.header("Space Debris Tracker - Coming Soon")
    st.write("Russia is delivering a space debris tracking system to Nigeria. SUKUN ORBIT will provide simple alerts when debris passes over Nigeria.")
    if st.button("Notify Me When It Launches"):
        st.success("You have been added to the notification list.")

if page == "PRO":
    st.header("SUKUN ORBIT PRO")
    st.write(f"Price for {user_city}: {price_c} per month")
    st.write("• WhatsApp alert 10 minutes before the ISS passes")
    st.write("• Unlimited measurements")
    st.write("• Unlimited saved places")
    if st.button("Upgrade to PRO"):
        st.success("Thank you. Our team will contact you.")

st.write("---")
st.write("SUKUN ORBIT © 2026 | Made in Osogbo, Nigeria")
