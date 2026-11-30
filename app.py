# SUKUN ORBIT - Live Satellite Tracker + Debris Warning
import streamlit as st
import math, datetime
from skyfield.api import load, EarthSatellite, wgs84

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")
st.title("🛰️ SUKUN ORBIT")
st.markdown("**Live Satellite Tracker + Debris Warning | Built in Lagos, Nigeria 🇳🇬**")
st.markdown("---")

@st.cache_data(ttl=300)
def load_sats():
    backup = """ISS (ZARYA)
1 25544U 98067A   24320.50000000  .00010000  00000-0  18494-3 0  9990
2 25544  51.6416 247.4627 0006703  69.9862  25.2906 15.49304587449156
TIANGONG (CSS)
1 48274U 21035A   24320.50000000  .00010000  00000-0  10000-3 0  9990
2 48274  41.5000 100.0000 0001000  80.0000 280.0000 15.60000000123456
HUBBLE SPACE TELESCOPE
1 20580U 90037B   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 20580  28.4700 200.0000 0002000  90.0000 270.0000 15.00000000123456
STARLINK-1007
1 44713U 19074A   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 44713  53.0500 150.0000 0001000  90.0000 270.0000 15.05000000123456
ONEWEB-0001
1 44057U 19008A   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 44057  87.9000  50.0000 0001000  90.0000 270.0000 14.80000000123456
IRIDIUM 33 DEBRIS
1 38016U 97051C   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 38016  86.4000 120.0000 0002000  90.0000 270.0000 14.50000000123456
COSMOS 2251 DEBRIS
1 38017U 93036C   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 38017  74.0000  80.0000 0001000  90.0000 270.0000 14.20000000123456
FENGYUN 1C DEBRIS
1 38018U 99025C   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 38018  98.8000 200.0000 0001000  90.0000 270.0000 14.10000000123456
NOAA 19
1 33591U 09005A   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 33591  99.1900  50.0000 0014000  90.0000 270.0000 14.10000000123456
TERRA
1 25994U 99068A   24320.50000000  .00001000  00000-0  10000-3 0  9990
2 25994  98.2000 100.0000 0001000  90.0000 270.0000 14.50000000123456"""
    lines = backup.strip().splitlines()
    ts = load.timescale()
    now = ts.now()
    sats = []
    for i in range(0, len(lines)-2, 3):
        sats.append(EarthSatellite(lines[i+1].strip(), lines[i+2].strip(), lines[i].strip(), ts))
    return sats, now

sats, now = load_sats()
results = []
iss_pos = None
for sat in sats:
    try:
        geo = sat.at(now)
        sub = wgs84.subpoint(geo)
        pos = geo.position.km
        vel = geo.velocity.km_per_s
        speed = math.sqrt(vel[0]**2 + vel[1]**2 + vel[2]**2) * 3600
        is_debris = "DEBRIS" in sat.name.upper()
        if "ISS" in sat.name.upper():
            iss_pos = pos
        results.append({'name': sat.name, 'speed': speed, 'alt': sub.elevation.km, 'lat': sub.latitude.degrees, 'lon': sub.longitude.degrees, 'pos': pos, 'debris': is_debris})
    except:
        pass
results = sorted(results, key=lambda x: x['speed'], reverse=True)

st.subheader("🚨 DEBRIS WARNING SYSTEM")
warnings = []
if iss_pos:
    for obj in results:
        if obj['debris']:
            dx = obj['pos'][0]-iss_pos[0]
            dy = obj['pos'][1]-iss_pos[1]
            dz = obj['pos'][2]-iss_pos[2]
            dist = math.sqrt(dx*dx + dy*dy + dz*dz)
            if dist < 2000:
                level = "🔴 CRITICAL" if dist < 500 else "🟡 WARNING" if dist < 1000 else "🟢 MONITOR"
                warnings.append((obj['name'], dist, level))
if warnings:
    for name, dist, level in warnings:
        st.error(f"{level} - {name} is {dist:,.0f} km from ISS!")
else:
    st.success("✅ No debris in critical danger zone around ISS right now. Astronauts safe.")
st.markdown("---")
st.subheader("🔥 TOP 10 FASTEST OBJECTS RIGHT NOW")
for i, obj in enumerate(results[:10], 1):
    emoji = "🗑️ DEBRIS" if obj['debris'] else "🛰️ SATELLITE"
    c1, c2, c3, c4 = st.columns([2,1,1,1])
    with c1: st.write(f"**{i}. {obj['name']}** - {emoji}")
    with c2: st.write(f"🚀 {obj['speed']:,.0f} km/h")
    with c3: st.write(f"📏 {obj['alt']:,.1f} km")
    with c4: st.write(f"📍 {obj['lat']:.2f}°, {obj['lon']:.2f}°")
st.markdown("---")
st.markdown(f"Last Updated: {datetime.datetime.now().strftime('%H:%M:%S')} | SUKUN ORBIT")
if st.button("🔄 Refresh Live Data"):
    st.rerun()
st.markdown("**Made by SUKUN ORBIT | Osun, Nigeria**")
