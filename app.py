import streamlit as st
import streamlit.components.v1 as components
import requests

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")
st.title("🛰️ SUKUN ORBIT")
st.write("Phase 0 - Make it work for 1 person")

tab1, tab2, tab3 = st.tabs(["🏠 Home", "🗺️ Real Map", "🛰️ ISS"])

with tab1:
    st.subheader("Welcome to Sukun - Peace from Space")
    st.write("See ISS fly over your house. Measure land. Save place.")
    st.write("If you can see this, Phase 0 has started.")

with tab2:
    st.subheader("Real Map")
    map_html = """
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <div id="map" style="height:450px;"></div>
    <script>
    var map = L.map('map').setView([7.77, 4.56], 12);
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}').addTo(map);
    L.marker([7.77, 4.56]).addTo(map).bindPopup('Osogbo');
    </script>
    """
    components.html(map_html, height=480)

with tab3:
    st.subheader("ISS Live Position")
    try:
        r = requests.get("http://api.open-notify.org/iss-now.json", timeout=5).json()
        pos = r["iss_position"]
        st.success(f"ISS is at Latitude: {pos['latitude']}, Longitude: {pos['longitude']}")
    except:
        st.warning("ISS API is not responding now. Try again later. But the app still opened - that is a win.")
