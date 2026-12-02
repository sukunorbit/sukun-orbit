import streamlit as st
import streamlit.components.v1 as components
import requests
import random

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")

if "user" not in st.session_state: st.session_state.user = None
if "is_guest" not in st.session_state: st.session_state.is_guest = False
if "page" not in st.session_state: st.session_state.page = "Dashboard"
if "saved" not in st.session_state: st.session_state.saved = []
if "discover_place" not in st.session_state: st.session_state.discover_place = None
if "route_to" not in st.session_state: st.session_state.route_to = None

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

HIDDEN_PLACES = [
    {"name": "Erin Ijesha Waterfall, Osun State", "lat": 7.60, "lon": 4.90, "desc": "A beautiful 7-step waterfall only 1 hour from Osogbo. Most people in Osogbo have never visited it!"},
    {"name": "Osun Sacred Grove, Osogbo", "lat": 7.76, "lon": 4.55, "desc": "UNESCO World Heritage Site in your own city! Many Osogbo people have never entered it."},
    {"name": "Idanre Hills, Ondo State", "lat": 7.10, "lon": 5.10, "desc": "660 steps up a mountain with an ancient town on top. 2 hours from Osogbo."},
    {"name": "Lekki Conservation Centre, Lagos", "lat": 6.44, "lon": 3.54, "desc": "Longest canopy walkway in Africa. 401 metres above the forest!"},
    {"name": "Zuma Rock, Abuja", "lat": 9.12, "lon": 7.68, "desc": "A giant rock with a face on it. You can see it from the road to Abuja."},
    {"name": "Kainji Lake National Park", "lat": 9.80, "lon": 4.60, "desc": "Lions, elephants and hippos in Nigeria! Most Nigerians dont know this park exists."},
    {"name": "Lake Retba - Pink Lake, Senegal", "lat": 14.84, "lon": -17.23, "desc": "A lake that is actually PINK! Because of special salt. In Africa!"},
    {"name": "Mount Kilimanjaro, Tanzania", "lat": -3.07, "lon": 37.35, "desc": "Highest mountain in Africa. You can see snow on it even though it is in Africa!"},
    {"name": "Victoria Falls, Zambia", "lat": -17.92, "lon": 25.85, "desc": "The biggest waterfall in the world. Twice as big as Niagara Falls."},
    {"name": "Pyramids of Giza, Egypt", "lat": 29.97, "lon": 31.13, "desc": "Built 4,500 years ago. Still standing."},
    {"name": "Santorini, Greece", "lat": 36.39, "lon": 25.46, "desc": "White houses on a cliff above blue sea."},
    {"name": "Machu Picchu, Peru", "lat": -13.16, "lon": -72.54, "desc": "A lost city in the clouds, built by the Incas 600 years ago."},
    {"name": "Great Wall of China", "lat": 40.43, "lon": 116.57, "desc": "21,000 km long. You can see it from space!"},
    {"name": "Petra, Jordan", "lat": 30.32, "lon": 35.44, "desc": "A whole city carved inside red rock."},
    {"name": "Antelope Canyon, USA", "lat": 36.95, "lon": -111.44, "desc": "A canyon that looks like flowing orange waves."},
    {"name": "Ha Long Bay, Vietnam", "lat": 20.91, "lon": 107.18, "desc": "1,600 islands rising from green water."},
    {"name": "Salar de Uyuni, Bolivia", "lat": -20.13, "lon": -67.49, "desc": "The worlds biggest salt flat. Becomes a giant mirror."},
    {"name": "Bora Bora, French Polynesia", "lat": -16.50, "lon": -151.74, "desc": "Houses on stilts over turquoise water."},
    {"name": "Aurora Borealis, Iceland", "lat": 64.96, "lon": -19.02, "desc": "Green lights dancing in the night sky."},
]

if st.session_state.user is None and not st.session_state.is_guest:
    st.title("SUKUN ORBIT")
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

st.write("Hello, " + str(st.session_state.user if st.session_state.user else "Guest") + " | " + user_city)

MENU_OPTIONS = ["Dashboard","ISS Tracker","Real Map","Discover","My Saved","Debris Tracker","PRO","Logout"]
current_idx = MENU_OPTIONS.index(st.session_state.page) if st.session_state.page in MENU_OPTIONS else 0
menu = st.selectbox("Menu", MENU_OPTIONS, index=current_idx, label_visibility="collapsed")
if menu == "Logout":
    st.session_state.user = None
    st.session_state.is_guest = False
    st.session_state.discover_place = None
    st.session_state.route_to = None
    st.rerun()
else:
    st.session_state.page = menu
page = st.session_state.page

if page == "Dashboard":
    st.header("Welcome to Your Dashboard")
    st.write("Your space tracking starts here.")
    st.metric("ISS Speed", "27,600 km/h")
    st.metric("ISS Altitude", "420 km")
    st.write("Saved Places: " + str(len(st.session_state.saved)))
    st.write("Your City: " + user_city)
    if st.button("Discover a Place You Dont Know"):
        st.session_state.page = "Discover"
        st.rerun()

if page == "ISS Tracker":
    st.header("ISS Tracker - " + user_city)
    try:
        d = requests.get("https://api.wheretheiss.at/v1/satellites/25544", timeout=10).json()
        st.metric("Speed", str(round(d["velocity"],0)) + " km/h")
        st.metric("Altitude", str(round(d["altitude"],1)) + " km")
        st.write("The ISS is currently over Latitude " + str(round(d["latitude"],2)) + ", Longitude " + str(round(d["longitude"],2)) + ".")
        try:
            r = requests.get("https://api.sunrise-sunset.org/json?lat=" + str(lat_c) + "&lng=" + str(lon_c) + "&formatted=0", timeout=10).json()
            st.write("Sunrise: " + r["results"]["sunrise"][11:16] + " | Sunset: " + r["results"]["sunset"][11:16])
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
    st.write("Draw your land to measure it. Click anywhere to see the place name.")
    show_lat, show_lon, show_zoom = lat_c, lon_c, 12
    dest_lat, dest_lon, dest_name = None, None, ""
    if st.session_state.route_to:
        dest_lat = st.session_state.route_to["lat"]
        dest_lon = st.session_state.route_to["lon"]
        dest_name = st.session_state.route_to["name"]
        show_lat, show_lon, show_zoom = dest_lat, dest_lon, 10
        st.success("Route: " + user_city + " to " + dest_name)
        st.info("Blue line = Road to follow. Stay inside SUKUN ORBIT - no Google Maps.")
        if st.button("Clear Route"):
            st.session_state.route_to = None
            st.session_state.discover_place = None
            st.rerun()
    elif st.session_state.discover_place:
        show_lat = st.session_state.discover_place["lat"]
        show_lon = st.session_state.discover_place["lon"]
        show_zoom = 14
        st.success("Showing: " + st.session_state.discover_place["name"])
    js_dest_lat = dest_lat if dest_lat is not None else 0
    js_dest_lon = dest_lon if dest_lon is not None else 0
    map_html = f"""
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <link rel="stylesheet" href="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script src="https://unpkg.com/leaflet-draw@1.0.4/dist/leaflet.draw.js"></script>
    <style>
      #map {{ height: 620px; width: 100%; border-radius: 12px; background: #ddd; }}
      #place-box {{ background: #eef6ff; padding: 12px; border-radius: 8px; margin-top: 10px; font-size: 15px; font-weight: 600; }}
      #route-box {{ background: #e6ffe6; padding: 12px; border-radius: 8px; margin-top: 10px; font-size: 15px; font-weight: 600; display: none; }}
      .leaflet-control-zoom a {{ width: 44px !important; height: 44px !important; line-height: 44px !important; font-size: 24px !important; }}
      .zoom-btn {{ padding: 12px 16px; background: #1A3A6B; color: white; border: none; border-radius: 8px; font-size: 16px; margin: 4px; }}
    </style>
    <input id="search" placeholder="Search any place in the world..." style="width:100%; padding:14px; margin-bottom:10px; border:2px solid #1A3A6B; border-radius:8px; font-size:16px;">
    <div id="map"></div>
    <div id="place-box">Click on the map or press My Location to see the place name here</div>
    <div id="route-box"></div>
    <div style="margin-top:10px; text-align:center;">
      <button class="zoom-btn" onclick="zoomIn()">+ Zoom In</button>
      <button class="zoom-btn" onclick="zoomOut()">- Zoom Out</button>
      <button class="zoom-btn" onclick="goHome()">My City</button>
      <button class="zoom-btn" onclick="findMe()">My Location</button>
    </div>
    <p style="font-size:13px; color:#555;">Tip: Use Street view to see city names clearly. Use Satellite view to see real houses and land.</p>
    <script>
    var homeLat = {show_lat};
    var homeLon = {show_lon};
    var startLat = {lat_c};
    var startLon = {lon_c};
    var destLat = {js_dest_lat};
    var destLon = {js_dest_lon};
    var map = L.map('map', {{ zoomControl: true, scrollWheelZoom: true, doubleClickZoom: true, touchZoom: true, tap: true, maxZoom: 20 }}).setView([homeLat, homeLon], {show_zoom});
    var street = L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{maxZoom: 20, maxNativeZoom: 19}}).addTo(map);
    var satLabels = L.tileLayer('https://mt1.google.com/vt/lyrs=y&x={{x}}&y={{y}}&z={{z}}', {{maxZoom: 20, maxNativeZoom: 20}});
    L.control.layers({{"Street - Shows City Names": street, "Satellite - Real Houses": satLabels}}).addTo(map);
    var drawn = new L.FeatureGroup(); map.addLayer(drawn);
    var drawControl = new L.Control.Draw({{edit:{{featureGroup: drawn}}, draw:{{polygon:true, polyline:true, rectangle:true, circle:true, marker:true}}}});
    map.addControl(drawControl);
    setTimeout(function(){{ map.invalidateSize(); }}, 500);
    setTimeout(function(){{ map.invalidateSize(); }}, 1500);
    if (destLat !== 0) {{
        var startMarker = L.marker([startLat, startLon]).addTo(map).bindPopup('Start: {user_city}');
        var destMarker = L.marker([destLat, destLon]).addTo(map).bindPopup('Destination');
        document.getElementById('route-box').style.display = 'block';
        document.getElementById('route-box').innerHTML = 'Loading route inside SUKUN ORBIT...';
        fetch('https://router.project-osrm.org/route/v1/driving/' + startLon + ',' + startLat + ';' + destLon + ',' + destLat + '?overview=full&geometries=geojson')
        .then(r=>r.json()).then(data=>{{
            if (data.routes && data.routes[0]) {{
                var coords = data.routes[0].geometry.coordinates.map(c=>[c[1], c[0]]);
                L.polyline(coords, {{color: 'blue', weight: 5}}).addTo(map);
                map.fitBounds(L.polyline(coords).getBounds());
                var distKm = (data.routes[0].distance/1000).toFixed(1);
                var mins = Math.round(data.routes[0].duration/60);
                var hrs = mins >= 60 ? Math.floor(mins/60) + 'h ' + (mins%60) + 'm' : mins + ' mins';
                document.getElementById('route-box').innerHTML = 'SUKUN ORBIT Route: ' + distKm + ' km, About ' + hrs + ' by road, Blue line = follow this road';
            }} else {{
                var straight = L.polyline([[startLat, startLon],[destLat, destLon]], {{color: 'blue', weight: 4, dashArray: '10,10'}}).addTo(map);
                map.fitBounds(straight.getBounds());
                document.getElementById('route-box').innerHTML = 'No road found (maybe too far / across sea). Dashed blue line shows straight direction.';
            }}
        }}).catch(()=>{{
            var straight2 = L.polyline([[startLat, startLon],[destLat, destLon]], {{color: 'blue', weight: 4, dashArray: '10,10'}}).addTo(map);
            map.fitBounds(straight2.getBounds());
            document.getElementById('route-box').innerHTML = 'Showing straight direction (road data not available).';
        }});
    }}
    map.on(L.Draw.Event.CREATED, function(e) {{
        var layer = e.layer;
        drawn.addLayer(layer);
        try {{
            if (layer.getLatLngs) {{
                var latlngs = layer.getLatLngs()[0];
                var area = L.GeometryUtil.geodesicArea(latlngs);
                var areaText = area > 10000 ? (area/10000).toFixed(2) + " hectares" : Math.round(area) + " sqm";
                layer.bindPopup("<b>Area:</b> " + areaText).openPopup();
                document.getElementById('place-box').innerHTML = "You drew a place - Area: " + areaText + " - Copy it to save below!";
            }}
        }} catch(err) {{}}
    }});
    function showPlaceName(la, lo, marker) {{
        document.getElementById('place-box').innerHTML = "Loading place name...";
        fetch('https://nominatim.openstreetmap.org/reverse?format=json&lat=' + la + '&lon=' + lo + '&zoom=18&addressdetails=1')
        .then(r=>r.json()).then(d=>{{
            var name = d.display_name || ("Lat " + la.toFixed(5) + ", Lon " + lo.toFixed(5));
            document.getElementById('place-box').innerHTML = "You are at: <br>" + name;
            if (marker) {{ marker.bindPopup(name).openPopup(); }}
        }}).catch(()=>{{
            document.getElementById('place-box').innerHTML = "Location: Lat " + la.toFixed(5) + ", Lon " + lo.toFixed(5);
        }});
    }}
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
    components.html(map_html, height=1000)
    st.subheader("Save This Place")
    s_name = st.text_input("Name (e.g. My Farm, My House)")
    s_note = st.text_input("Note (e.g. 600 sqm)")
    if st.button("Save"):
        if s_name:
            st.session_state.saved.append({"name": s_name, "note": s_note, "city": user_city})
            st.success(s_name + " saved.")
        else:
            st.warning("Please enter a name.")

if page == "Discover":
    st.header("Discover - Places You Dont Know")
    st.write("You are in " + user_city + ". There are amazing places near you and around the world you have never seen.")
    st.write("---")
    st.subheader("Surprise Me - I Want To See Something New")
    if st.button("SURPRISE ME!"):
        st.session_state.discover_place = random.choice(HIDDEN_PLACES)
        st.session_state.route_to = None
        st.rerun()
    if st.session_state.discover_place:
        p = st.session_state.discover_place
        st.success(p["name"])
        st.write(p["desc"])
        st.write("Location: " + str(p["lat"]) + ", " + str(p["lon"]))
        c1, c2 = st.columns(2)
        with c1:
            if st.button("View On My Map"):
                st.session_state.route_to = None
                st.session_state.page = "Real Map"
                st.rerun()
        with c2:
            if st.button("Get Directions Inside App"):
                st.session_state.route_to = p
                st.session_state.page = "Real Map"
                st.rerun()
    st.write("---")
    st.subheader("Near Me - What Is Around My City?")
    cat = st.selectbox("What do you want to find near you?", ["Hospital", "School", "Market", "Fuel Station", "Church", "Mosque", "Restaurant"])
    if st.button("Search Near Me"):
        try:
            q = cat + " near " + user_city
            r = requests.get("https://nominatim.openstreetmap.org/search?format=json&limit=5&q=" + q, headers={"User-Agent": "SukunOrbit"}, timeout=10).json()
            if r:
                for item in r:
                    first_name = item["display_name"].split(",")[0]
                    st.write(first_name)
                    st.write(item["display_name"])
                    if st.button("Directions Inside App to " + first_name, key=item["display_name"]):
                        st.session_state.route_to = {"name": first_name, "lat": float(item["lat"]), "lon": float(item["lon"])}
                        st.session_state.discover_place = None
                        st.session_state.page = "Real Map"
                        st.rerun()
                    st.write("---")
            else:
                st.info("No results found. Try another category.")
        except:
            st.error("Network slow. Try again.")
    st.write("---")
    st.subheader("All Hidden Places")
    for p in HIDDEN_PLACES:
        with st.expander(p["name"]):
            st.write(p["desc"])
            if st.button("View " + p["name"], key=p["name"]):
                st.session_state.discover_place = p
                st.session_state.route_to = None
                st.rerun()

if page == "My Saved":
    st.header("My Saved Places")
    if not st.session_state.saved:
        st.info("You have not saved any places yet.")
    else:
        for s in st.session_state.saved:
            line = s["name"] + " - " + s["note"] + " | " + s["city"]
            st.write(line)

if page == "Debris Tracker":
    st.header("Space Debris Tracker - Coming Soon")
    st.write("Russia is delivering a space debris tracking system to Nigeria. SUKUN ORBIT will provide simple alerts when debris passes over Nigeria.")
    if st.button("Notify Me When It Launches"):
        st.success("You have been added to the notification list.")

if page == "PRO":
    st.header("SUKUN ORBIT PRO")
    st.write("Price for " + user_city + ": " + price_c + " per month")
    st.write("WhatsApp alert 10 minutes before the ISS passes")
    st.write("Unlimited measurements")
    st.write("Unlimited saved places")
    if st.button("Upgrade to PRO"):
        st.success("Thank you. Our team will contact you.")

st.write("---")
st.write("SUKUN ORBIT 2026 | Made in Osogbo, Nigeria")
