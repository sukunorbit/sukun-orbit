import streamlit as st

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="wide")

if "user" not in st.session_state: st.session_state.user = None
if "is_guest" not in st.session_state: st.session_state.is_guest = False
if "auth_mode" not in st.session_state: st.session_state.auth_mode = "landing"
if "country" not in st.session_state: st.session_state.country = "Nigeria"
if "language" not in st.session_state: st.session_state.language = "English"
if "page" not in st.session_state: st.session_state.page = "Home"

COUNTRY_LANG = {
    "Nigeria": "English", "Ghana": "English", "Kenya": "Swahili",
    "Tanzania": "Swahili", "South Africa": "English", "Egypt": "Arabic",
    "Senegal": "French", "Cameroon": "French", "Ivory Coast": "French",
    "Brazil": "Portuguese", "Angola": "Portuguese", "Mexico": "Spanish",
    "Spain": "Spanish", "Saudi Arabia": "Arabic", "India": "English",
    "China": "Chinese", "USA": "English", "UK": "English",
    "France": "French", "Germany": "English",
}
LANGUAGES = ["English","Yoruba","Hausa","Igbo","Pidgin","French","Arabic","Spanish","Portuguese","Swahili","Hindi","Chinese"]

TEXTS = {
    "English": {"welcome":"Welcome to SUKUN ORBIT","sub":"Track the Space Station. Explore Your World. Discover Places You Never Knew.","signup":"SIGN UP - Create Account","login":"LOGIN","guest":"Continue as Guest","learn":"LEARN SPACE - Tap a Planet","learn_lock":"To learn about space, please create a FREE account first. It takes 30 seconds.","guest_info":"Guest = You can look around, but you CANNOT use Map, Save, or Directions. Sign Up is FREE."},
    "Yoruba": {"welcome":"Kaabo si SUKUN ORBIT","sub":"Tọpinpin Ibusọ̀ Ọkọ̀ Ofurufu. Ṣawari Ayé Rẹ.","signup":"FORUKỌSILẸ - Ṣẹda Account","login":"WOLE","guest":"Tẹsiwaju bi Alejo","learn":"KỌ ẸKỌ NIPA OFURUFU","learn_lock":"Lati kọ nipa ofurufu, jọwọ ṣẹda account ọfẹ.","guest_info":"Alejo = O le wo, ṣugbọn o KO le lo Maapu. Forukọsilẹ jẹ ỌFẸ."},
    "Pidgin": {"welcome":"Welcome to SUKUN ORBIT","sub":"Follow Space Station. Explore Your World.","signup":"SIGN UP - Create Account","login":"LOGIN","guest":"Continue as Guest","learn":"LEARN SPACE","learn_lock":"To learn about space, abeg create FREE account first.","guest_info":"Guest = You fit look, but you NO fit use Map. Sign Up na FREE."},
}
def T(key):
    lang = st.session_state.language
    d = TEXTS.get(lang, TEXTS["English"])
    return d.get(key, TEXTS["English"].get(key,""))

if st.session_state.user is None and not st.session_state.is_guest:
    if st.session_state.auth_mode == "landing":
        c1, c2 = st.columns(2)
        with c1:
            new_country = st.selectbox("Your Country", list(COUNTRY_LANG.keys()), index=list(COUNTRY_LANG.keys()).index(st.session_state.country))
            if new_country != st.session_state.country:
                st.session_state.country = new_country
                st.session_state.language = COUNTRY_LANG[new_country]
                st.rerun()
        with c2:
            new_lang = st.selectbox("Language / Èdè", LANGUAGES, index=LANGUAGES.index(st.session_state.language) if st.session_state.language in LANGUAGES else 0)
            if new_lang != st.session_state.language:
                st.session_state.language = new_lang
                st.rerun()

        st.markdown("""
        <style>
        .space { text-align:center; background: #050A1A; padding: 20px 5px 10px 5px; border-radius: 20px; overflow:hidden; }
        .sun { width: 64px; height: 64px; background: radial-gradient(circle, #FFD700, #FF8C00); border-radius: 50%; margin: 0 auto; box-shadow: 0 0 40px #FFD700; }
        .sun-label { color:#FFD700; font-weight:bold; font-size:12px; }
        .orbit { border: 1px dashed #3A5A8A; border-radius: 50%; position: relative; margin: 0 auto; }
        .planet { position:absolute; border-radius:50%; display:flex; align-items:center; justify-content:center; color:white; font-size:9px; font-weight:bold; }
        @keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
        </style>
        <div class="space">
          <div style="color:white; font-size:34px; font-weight:800;">SUKUN ORBIT</div>
          <div style="color:#A9C1FF; font-size:14px;">Track the Space Station. Explore Your World.</div>
          <div style="position:relative; height:340px; margin-top:10px;">
            <div style="position:absolute; left:50%; top:50%; transform:translate(-50%,-50%);">
              <div class="sun"></div><div class="sun-label">SUN</div>
            </div>
            <div class="orbit" style="width:110px; height:110px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 6s linear infinite;"><div class="planet" style="width:16px; height:16px; background:#9C8E84; top:-8px; left:50%;">Mercury</div></div>
            <div class="orbit" style="width:150px; height:150px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 10s linear infinite;"><div class="planet" style="width:20px; height:20px; background:#E6B800; top:-10px; left:50%;">Venus</div></div>
            <div class="orbit" style="width:190px; height:190px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 14s linear infinite;"><div class="planet" style="width:22px; height:22px; background:#2E86FF; top:-11px; left:50%;">Earth</div></div>
            <div class="orbit" style="width:230px; height:230px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 18s linear infinite;"><div class="planet" style="width:18px; height:18px; background:#FF5A2A; top:-9px; left:50%;">Mars</div></div>
            <div class="orbit" style="width:280px; height:280px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 26s linear infinite;"><div class="planet" style="width:34px; height:34px; background:#D4A373; top:-17px; left:50%;">Jupiter</div></div>
            <div class="orbit" style="width:320px; height:320px; position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); animation: spin 34s linear infinite;"><div class="planet" style="width:28px; height:28px; background:#E8C97A; top:-14px; left:50%; border:2px solid #fff;">Saturn</div></div>
          </div>
          <div style="color:#ccc; font-size:12px; margin-top:5px;">Uranus & Neptune are far away — You will see them fully after you Sign Up in Learn Space</div>
          <div style="color:#FFD700; font-size:12px;">Made in Osogbo, Nigeria — For The Whole World</div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.write(T("welcome"))
        st.write(T("sub"))
        a1, a2, a3 = st.columns(3)
        with a1:
            if st.button(T("signup"), type="primary", use_container_width=True):
                st.session_state.auth_mode = "signup"
                st.rerun()
        with a2:
            if st.button(T("login"), use_container_width=True):
                st.session_state.auth_mode = "login"
                st.rerun()
        with a3:
            if st.button(T("guest"), use_container_width=True):
                st.session_state.is_guest = True
                st.session_state.page = "Home"
                st.rerun()
        if st.button(T("learn"), use_container_width=True):
            st.warning(T("learn_lock"))
        st.info(T("guest_info"))
        st.stop()

    if st.session_state.auth_mode == "signup":
        st.title(T("signup"))
        if st.button("Back"):
            st.session_state.auth_mode = "landing"
            st.rerun()
        st.info("PART 2 coming next: Here we will add Gmail Code verification. For now in Part 1, just type your name to test.")
        name = st.text_input("Full Name")
        if st.button("Create Account (Test Mode - Part 1)", type="primary"):
            if name:
                st.session_state.user = name
                st.session_state.auth_mode = "landing"
                st.rerun()
            else:
                st.warning("Please type your name.")
        st.stop()

    if st.session_state.auth_mode == "login":
        st.title(T("login"))
        if st.button("Back"):
            st.session_state.auth_mode = "landing"
            st.rerun()
        st.info("PART 2 coming next: Real login with Gmail + Code. For now, type any name to test.")
        name = st.text_input("Your Name")
        if st.button("Login (Test Mode - Part 1)", type="primary"):
            if name:
                st.session_state.user = name
                st.session_state.auth_mode = "landing"
                st.rerun()
        st.stop()

if st.session_state.is_guest:
    st.warning("GUEST MODE - Look only. Sign Up FREE to unlock Map, Save, Directions and Learn Space.")
    if st.button("Sign Up FREE To Unlock"):
        st.session_state.is_guest = False
        st.session_state.auth_mode = "signup"
        st.rerun()
else:
    st.write("Hello, " + str(st.session_state.user) + " | Country: " + st.session_state.country + " | Language: " + st.session_state.language)

st.header("Home - Part 1 Works!")
st.write("If you see Sun + Planets moving on first page, Part 1 is SUCCESS.")
st.write("Next: Part 2 = Gmail Code + Real Account + Dashboard")
st.write("Next: Part 3 = Real Map + Your Exact GPS + Save + Measure")
st.write("Next: Part 4 = Discover + School Near Me + Learn Space + ISS Tracker + Debris Tracker")
st.write("Next: Part 5 = All 195 Countries + PRO + Share on WhatsApp + Final Look")

if st.button("Logout"):
    st.session_state.user = None
    st.session_state.is_guest = False
    st.session_state.auth_mode = "landing"
    st.rerun()





# ================= PART 2: REAL ACCOUNT + DASHBOARD =================
# This replaces the Test Mode in Part 1 with real Signup/Login using Gmail Code

if "users_db" not in st.session_state:
    st.session_state.users_db = {}  # {email: {"name":..., "password":..., "pro": False, "free_measures": 1}}
if "pending_code" not in st.session_state:
    st.session_state.pending_code = None
if "pending_email" not in st.session_state:
    st.session_state.pending_email = None
if "pro" not in st.session_state:
    st.session_state.pro = False
if "free_measures_left" not in st.session_state:
    st.session_state.free_measures_left = 1

# --- If user is on signup/login screens, we handle it here ---
# We override Part 1 test screens by checking auth_mode again
# Note: Part 1 already handled landing, we now handle real auth below

if st.session_state.user is None and not st.session_state.is_guest:
    if st.session_state.auth_mode == "signup":
        st.title("SIGN UP - Create Account")
        if st.button("Back"):
            st.session_state.auth_mode = "landing"
            st.session_state.pending_code = None
            st.rerun()
        st.info("Step 1: Type your Name + Gmail. We will send you a 6-digit code. For now in testing, the code will show on screen so you can test without email setup.")
        name_in = st.text_input("Full Name", key="su_name")
        email_in = st.text_input("Gmail / Email", key="su_email").lower().strip()
        if st.button("Send Me Code", type="primary"):
            if not name_in or not email_in or "@" not in email_in:
                st.warning("Please type your Name and correct Gmail.")
            else:
                import random
                code = str(random.randint(100000, 999999))
                st.session_state.pending_code = code
                st.session_state.pending_email = email_in
                st.session_state.temp_name = name_in
                st.success(f"Code sent to {email_in} (TEST MODE - Your code is: {code})")
                st.rerun()
        if st.session_state.pending_code:
            st.write("---")
            st.write(f"Enter code sent to {st.session_state.pending_email}")
            code_in = st.text_input("6-Digit Code", key="su_code")
            if st.button("Verify Code & Create Account", type="primary"):
                if code_in == st.session_state.pending_code:
                    email = st.session_state.pending_email
                    st.session_state.users_db[email] = {"name": st.session_state.temp_name, "pro": False, "free_measures": 1}
                    st.session_state.user = st.session_state.temp_name
                    st.session_state.user_email = email
                    st.session_state.pro = False
                    st.session_state.free_measures_left = 1
                    st.session_state.pending_code = None
                    st.session_state.auth_mode = "landing"
                    st.success("Account Created! Welcome to SUKUN ORBIT!")
                    st.rerun()
                else:
                    st.error("Wrong code. Try again.")
        st.stop()

    if st.session_state.auth_mode == "login":
        st.title("LOGIN")
        if st.button("Back"):
            st.session_state.auth_mode = "landing"
            st.session_state.pending_code = None
            st.rerun()
        st.info("Type your Gmail. We will send you a login code.")
        email_in = st.text_input("Your Gmail / Email", key="li_email").lower().strip()
        if st.button("Send Login Code", type="primary"):
            if email_in in st.session_state.users_db:
                import random
                code = str(random.randint(100000, 999999))
                st.session_state.pending_code = code
                st.session_state.pending_email = email_in
                st.success(f"Code sent (TEST MODE - Your code is: {code})")
                st.rerun()
            else:
                st.error("No account with this Gmail. Please Sign Up first.")
        if st.session_state.pending_code:
            st.write("---")
            code_in = st.text_input("6-Digit Code", key="li_code")
            if st.button("Verify & Login", type="primary"):
                if code_in == st.session_state.pending_code:
                    email = st.session_state.pending_email
                    user_data = st.session_state.users_db[email]
                    st.session_state.user = user_data["name"]
                    st.session_state.user_email = email
                    st.session_state.pro = user_data.get("pro", False)
                    st.session_state.free_measures_left = user_data.get("free_measures", 1)
                    st.session_state.pending_code = None
                    st.session_state.auth_mode = "landing"
                    st.success(f"Welcome back, {user_data['name']}!")
                    st.rerun()
                else:
                    st.error("Wrong code.")
        st.stop()

# --- DASHBOARD for logged-in user (shows after login) ---
if st.session_state.user is not None and not st.session_state.is_guest:
    st.markdown("---")
    st.markdown(f"### 👋 Hello, {st.session_state.user}")
    col_p1, col_p2, col_p3 = st.columns(3)
    with col_p1:
        st.metric("Country", st.session_state.country)
    with col_p2:
        st.metric("Language", st.session_state.language)
    with col_p3:
        if st.session_state.pro:
            st.success("⭐ PRO ACTIVE")
        else:
            st.info("FREE Plan")
            if st.button("Go PRO - ₦1,500"):
                st.info("PRO coming in Part 5. For now, you are on FREE plan.")
    st.write("**What do you want to do today?**")
    d1, d2, d3, d4 = st.columns(4)
    with d1:
        if st.button("📍 Measure Land\n(Part 3)", use_container_width=True):
            st.session_state.page = "Measure"
    with d2:
        if st.button("🌍 Learn Space\n(Part 4)", use_container_width=True):
            st.session_state.page = "Learn"
    with d3:
        if st.button("🛰️ Track ISS\n(Part 4)", use_container_width=True):
            st.session_state.page = "ISS"
    with d4:
        if st.button("🔍 Discover\n(Part 4)", use_container_width=True):
            st.session_state.page = "Discover"
    st.caption("Part 3 and Part 4 buttons are ready. They will work fully when we paste Part 3 and Part 4 next.")
    st.markdown("---")
# ================= END PART 2 =================


# ================= PART 3: MEASURE LAND - PLOTS FIRST =================
if st.session_state.page == "Measure":
    st.header("📍 Measure Land - Plots First")
    st.write("Walk to each corner of your land. Tap to add point. Or type GPS from your phone.")

    if not st.session_state.pro and st.session_state.free_measures_left <= 0:
        st.error("🔒 You used your FREE 1 Measure.")
        st.write("To measure more land, go PRO - ₦1,500 for EVERYTHING.")
        if st.button("Go PRO - ₦1,500 - Unlock All Measures", type="primary"):
            st.info("PRO payment comes in Part 5. For testing, tap below to unlock PRO.")
        if st.button("Unlock PRO (Test Mode - Part 3)"):
            st.session_state.pro = True
            if "user_email" in st.session_state and st.session_state.user_email in st.session_state.users_db:
                st.session_state.users_db[st.session_state.user_email]["pro"] = True
            st.success("PRO Unlocked for testing!")
            st.rerun()
        if st.button("Back to Home"):
            st.session_state.page = "Home"
            st.rerun()
        st.stop()

    if st.session_state.pro:
        st.success("⭐ PRO ACTIVE - Unlimited Measures")
    else:
        st.info(f"FREE Plan: You have {st.session_state.free_measures_left} FREE measure left. After that, PRO ₦1,500 unlocks unlimited.")

    if "measure_points" not in st.session_state:
        st.session_state.measure_points = []
    if "current_lat" not in st.session_state:
        st.session_state.current_lat = 7.77
    if "current_lon" not in st.session_state:
        st.session_state.current_lon = 4.56

    st.write("**Step 1: Where are you?**")
    c_lat, c_lon = st.columns(2)
    with c_lat:
        lat_in = st.number_input("Your Latitude (e.g. 7.77 for Osogbo)", value=st.session_state.current_lat, format="%.6f")
    with c_lon:
        lon_in = st.number_input("Your Longitude (e.g. 4.56 for Osogbo)", value=st.session_state.current_lon, format="%.6f")
    st.caption("How to get GPS: Open Google Maps on your phone > Long press your location > Copy the numbers. Latitude is first, Longitude is second.")
    if st.button("Use This Location As Point"):
        st.session_state.measure_points.append((lat_in, lon_in))
        st.success(f"Point {len(st.session_state.measure_points)} added: {lat_in}, {lon_in}")
        st.rerun()

    # Quick Test Points for Osogbo - so you can test without walking
    if st.button("Test With Sample Land in Osogbo (4 corners)"):
        st.session_state.measure_points = [(7.770000, 4.560000), (7.770000, 4.561000), (7.771000, 4.561000), (7.771000, 4.560000)]
        st.rerun()

    if st.session_state.measure_points:
        st.write(f"**Points Added: {len(st.session_state.measure_points)}**")
        for i, (la, lo) in enumerate(st.session_state.measure_points):
            st.write(f"Corner {i+1}: {la}, {lo}")
        if st.button("Clear All Points"):
            st.session_state.measure_points = []
            st.rerun()
                # Show on map - FIXED: Small pins + Land Outline, not big red flower
        try:
            import pydeck as pdk
            import pandas as pd
            pts = st.session_state.measure_points
            df = pd.DataFrame(pts, columns=["lat", "lon"])
            # Polygon layer - draws outline of your land
            polygon_data = [{"polygon": [[lo, la] for la, lo in pts + [pts[0]]]}] if len(pts) >= 3 else []
            layers = [
                pdk.Layer(
                    "ScatterplotLayer",
                    data=df,
                    get_position=["lon", "lat"],
                    get_radius=5,
                    get_color=[255, 215, 0],
                    pickable=True,
                ),
            ]
            if polygon_data:
                layers.append(
                    pdk.Layer(
                        "PolygonLayer",
                        data=polygon_data,
                        get_polygon="polygon",
                        get_fill_color=[46, 134, 255, 80],
                        get_line_color=[255, 215, 0],
                        get_line_width=3,
                    )
                )
            view = pdk.ViewState(
                latitude=sum([p[0] for p in pts])/len(pts),
                longitude=sum([p[1] for p in pts])/len(pts),
                zoom=16,
                pitch=0,
            )
            st.pydeck_chart(pdk.Deck(layers=layers, initial_view_state=view, map_style="mapbox://styles/mapbox/dark-v10"))
            st.caption("Yellow dots = Your corners. Blue shape = Your land. This is your real land outline.")
        except Exception as e:
            st.write(f"Map preview loading... {e}")

    if len(st.session_state.measure_points) >= 3:
        if st.button("CALCULATE MY LAND SIZE", type="primary"):
            import math
            pts = st.session_state.measure_points
            # Convert lat/lon to meters using simple equirectangular approx
            R = 6371000
            lat0 = math.radians(pts[0][0])
            x = []
            y = []
            for la, lo in pts:
                x.append(math.radians(lo) * R * math.cos(lat0))
                y.append(math.radians(la) * R)
            # Shoelace formula
            area = 0
            n = len(pts)
            for i in range(n):
                j = (i+1) % n
                area += x[i]*y[j] - x[j]*y[i]
            area_sqm = abs(area) / 2

            # Conversions - PLOTS FIRST as you decided
            # 1 Plot in Nigeria = 450 sqm (standard, we show this clearly)
            plots = area_sqm / 450
            acres = area_sqm / 4046.86
            hectares = area_sqm / 10000

            st.markdown("---")
            st.markdown("### 📐 YOUR LAND RESULT")
            # PLOTS FIRST - BIG
            st.markdown(f"<div style='background:#050A1A; padding:20px; border-radius:15px; text-align:center;'><div style='color:#FFD700; font-size:16px;'>YOUR LAND SIZE</div><div style='color:white; font-size:48px; font-weight:800;'>{plots:.2f} PLOTS</div><div style='color:#A9C1FF; font-size:14px;'>1 Plot = 450 sqm (Nigerian Standard)</div></div>", unsafe_allow_html=True)
            st.write("")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Square Meters", f"{area_sqm:.1f} sqm")
            with c2:
                st.metric("Acres", f"{acres:.3f} acres")
            with c3:
                st.metric("Hectares", f"{hectares:.3f} ha")
            st.success(f"This land is about {plots:.2f} plots. If one plot in your area is ₦500,000, this land is about ₦{plots*500000:,.0f}.")
            st.info("Share this with your family. No more cheating on land size.")

            # Use up free measure if not PRO
            if not st.session_state.pro:
                st.session_state.free_measures_left = 0
                if "user_email" in st.session_state and st.session_state.user_email in st.session_state.users_db:
                    st.session_state.users_db[st.session_state.user_email]["free_measures"] = 0
                st.warning("FREE measure used. Next measure needs PRO ₦1,500.")
    elif len(st.session_state.measure_points) > 0:
        st.warning("Add at least 3 corners to calculate. A land needs at least 3 corners.")

    if st.button("Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    st.stop()
# ================= END PART 3 =================
