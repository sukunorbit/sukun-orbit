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
    st.write("Switch between Street and Satellite. Search for any place.")

    map_html = """
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <div style="margin-bottom:10px; display:flex; gap:8px;">
      <input id="search" placeholder="Search place e.g Osogbo, Ibadan, Lagos..." style="flex:1; padding:12px; border-radius:10px; border:1px solid #ccc;">
      <button onclick="doSearch()" style="padding:12px 16px; border-radius:10px; background:#FFD700; border:none; font-weight:bold;">Search</button>
    </div>
    <div id="map" style="height:500px; border-radius:12px;"></div>
    <script>
    var map = L.map('map').setView([7.77, 4.56], 13);

    var street = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19}).addTo(map);
    var satellite = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {maxZoom: 19});
    var labels = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}', {maxZoom: 19});

    // Start with Satellite + Labels so you see both photo and names
    satellite.addTo(map);
    labels.addTo(map);

    L.control.layers({"Street": street, "Satellite": satellite}).addTo(map);

    // When user switches to Satellite, keep labels. When Street, hide labels
    map.on('baselayerchange', function(e){
      if(e.name === 'Satellite'){ map.addLayer(labels); }
      else { map.removeLayer(labels); }
    });

    L.marker([7.77, 4.56]).addTo(map).bindPopup('Osogbo').openPopup();

    function doSearch(){
      var q = document.getElementById('search').value;
      if(!q) return;
      fetch('https://nominatim.openstreetmap.org/search?format=json&q=' + encodeURIComponent(q))
        .then(r => r.json())
        .then(d => {
          if(d[0]){
            map.setView([d[0].lat, d[0].lon], 14);
            L.marker([d[0].lat, d[0].lon]).addTo(map).bindPopup(q).openPopup();
          } else { alert('Place not found'); }
        });
    }
    document.getElementById('search').addEventListener('change', doSearch);
    </script>
    """
    components.html(map_html, height=580)

with tab3:
    st.subheader("ISS Live Position")
    try:
        r = requests.get("http://api.open-notify.org/iss-now.json", timeout=5).json()
        pos = r["iss_position"]
        st.success(f"ISS is at Latitude: {pos['latitude']}, Longitude: {pos['longitude']}")
    except:
        st.warning("ISS data is not available right now. Please try again.")
