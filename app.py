import streamlit as st
import streamlit.components.v1 as components
import requests

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")

st.title("🛰️ SUKUN ORBIT")
st.write("Real Satellite Map • Measure Land • Track ISS Over Your House")

tab1, tab2, tab3 = st.tabs(["🏠 Home", "🗺️ Real Map", "🛰️ ISS"])

with tab1:
    st.subheader("Welcome to Sukun - Peace from Space")
    st.write("See ISS fly over your house. Measure land. Save place.")

with tab2:
    st.subheader("Real Map")
    st.write("Use Street for clear names. Use Hybrid for satellite with names.")

    map_html = """
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <div style="margin-bottom:10px; display:flex; gap:8px;">
      <input id="search" placeholder="Search any place..." style="flex:1; padding:12px; border-radius:10px; border:1px solid #ccc; color:black;">
      <button onclick="doSearch()" style="padding:12px 16px; border-radius:10px; background:#FFD700; border:none; font-weight:bold;">Search</button>
    </div>
    <div id="map" style="height:520px; border-radius:12px; background:#eee;"></div>
    <div style="margin-top:10px; text-align:center;">
      <button onclick="zoomIn()" style="padding:10px 16px; border-radius:8px; border:1px solid #ccc; background:white;">+ Zoom In</button>
      <button onclick="zoomOut()" style="padding:10px 16px; border-radius:8px; border:1px solid #ccc; background:white;">- Zoom Out</button>
      <button onclick="findMe()" style="padding:10px 16px; border-radius:8px; border:1px solid #ccc; background:white;">My Location</button>
    </div>
    <script>
    var map = L.map('map', {zoomControl: true, scrollWheelZoom: true}).setView([7.77, 4.56], 12);

    // STREET - OpenStreetMap, free, no key, shows all names
    var street = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19, attribution: 'OpenStreetMap'
    }).addTo(map);

    // HYBRID - Google Satellite + Names in one layer, free, no key
    var hybrid = L.tileLayer('https://mt1.google.com/vt/lyrs=y&x={x}&y={y}&z={z}', {
      maxZoom: 20, attribution: 'Google'
    });

    // SATELLITE ONLY - Esri, free, no key
    var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
      maxZoom: 19, attribution: 'Esri'
    });

    L.control.layers({
      "Street - Clear Names": street,
      "Hybrid - Satellite + Names": hybrid,
      "Satellite Only": satellite
    }).addTo(map);

    function zoomIn(){ map.zoomIn(); }
    function zoomOut(){ map.zoomOut(); }
    function findMe(){
      if(navigator.geolocation){
        navigator.geolocation.getCurrentPosition(function(pos){
          map.flyTo([pos.coords.latitude, pos.coords.longitude], 15, {duration: 1.2});
          L.marker([pos.coords.latitude, pos.coords.longitude]).addTo(map).bindPopup('You are here').openPopup();
        });
      }
    }
    function doSearch(){
      var q = document.getElementById('search').value;
      if(!q) return;
      fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q=' + encodeURIComponent(q))
        .then(r => r.json())
        .then(d => {
          if(d[0]){
            map.flyTo([parseFloat(d[0].lat), parseFloat(d[0].lon)], 15, {duration: 1.2});
            L.marker([d[0].lat, d[0].lon]).addTo(map).bindPopup(d[0].display_name).openPopup();
          } else { alert('Place not found. Try a town or city name like Osogbo, Ibadan, Lagos.'); }
        });
    }
    document.getElementById('search').addEventListener('change', doSearch);
    </script>
    """
    components.html(map_html, height=600)

with tab3:
    st.subheader("ISS Live Position")
    try:
        r = requests.get("http://api.open-notify.org/iss-now.json", timeout=5).json()
        pos = r["iss_position"]
        st.success(f"ISS is at Latitude: {pos['latitude']}, Longitude: {pos['longitude']}")
    except:
        st.warning("ISS data is not available right now. Please try again.")
