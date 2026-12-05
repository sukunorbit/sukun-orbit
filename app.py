import streamlit as st
import math

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🪐", layout="centered")

# ===== CREATE ALL MEMORY FIRST - THIS FIXES YOUR ERROR =====
if "user" not in st.session_state:
    st.session_state.user = None
if "is_guest" not in st.session_state:
    st.session_state.is_guest = False
if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "landing"
if "page" not in st.session_state:
    st.session_state.page = "Home"
if "country" not in st.session_state:
    st.session_state.country = "Nigeria"
if "language" not in st.session_state:
    st.session_state.language = "English"
if "pro" not in st.session_state:
    st.session_state.pro = False
if "free_measures_left" not in st.session_state:
    st.session_state.free_measures_left = 1
if "measure_points" not in st.session_state:
    st.session_state.measure_points = []
if "current_lat" not in st.session_state:
    st.session_state.current_lat = 7.77
if "current_lon" not in st.session_state:
    st.session_state.current_lon = 4.56
if "user_email" not in st.session_state:
    st.session_state.user_email = ""
if "users_db" not in st.session_state:
    st.session_state.users_db = {}

COUNTRY_LANG = {"Nigeria": "English", "Ghana": "English", "Kenya": "English", "USA": "English", "UK": "English", "India": "English", "Pakistan": "Urdu", "Bangladesh": "Bengali", "France": "French", "Spain": "Spanish", "Brazil": "Portuguese"}
LANGUAGES = ["English", "Yoruba", "Hausa", "Igbo", "French", "Spanish", "Urdu", "Bengali", "Portuguese"]

def T(key):
    texts = {
        "welcome": "Welcome to SUKUN ORBIT",
        "sub": "Track the Space Station. Explore Your World.",
        "signup": "SIGN UP",
        "login": "LOGIN",
        "guest": "Continue as Guest",
        "learn": "Learn Space",
        "learn_lock": "Sign up to unlock Learn Space",
        "guest_info": "Guest can try Measure Land 1 time free."
    }
    return texts.get(key, key)

# ================= PART 0 END - PART 1 STARTS AFTER THIS =================


# ================= PART 1: LANDING =================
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
            new_lang = st.selectbox("Language / Ede", LANGUAGES, index=LANGUAGES.index(st.session_state.language) if st.session_state.language in LANGUAGES else 0)
            if new_lang != st.session_state.language:
                st.session_state.language = new_lang
                st.rerun()

        st.markdown("""
        <style>
        .nasa-box { background: #02020F; border-radius: 20px; padding: 15px 10px; border: 1px solid #1A2A55; }
        .nasa-title { text-align:center; color:white; font-size:34px; font-weight:800; }
        .nasa-sub { text-align:center; color:#A9C1FF; font-size:13px; margin-bottom:10px; }
        .solar { position: relative; height: 640px; }
        .sun-big { position:absolute; left:-110px; bottom:-90px; width:320px; height:320px; border-radius:50%; background: radial-gradient(circle at 60% 40%, #FFEA00 0%, #FF9500 30%, #FF4D00 60%, #FF2200 100%); box-shadow: 0 0 80px #FF6A00, 0 0 150px #FFAA00; }
        .planet-row { position:absolute; left:0; right:0; display:flex; align-items:center; justify-content:center; gap:12px; }
        .planet-label { color:#FFD700; font-size:13px; font-weight:700; width:90px; text-align:right; line-height:1.1; }
        .planet-label span { color:white; font-weight:400; font-size:12px; display:block; }
        .line-dot { width:38px; height:1px; background:white; position:relative; }
        .line-dot:after { content:''; position:absolute; right:-4px; top:-3px; width:7px; height:7px; background:white; border-radius:50%; }
        .ball { border-radius:50%; }
        .mercury { width:38px; height:38px; background: radial-gradient(circle at 30% 30%, #D9D9D9, #8A8A8A 50%, #4A4A4A); }
        .venus { width:50px; height:50px; background: radial-gradient(circle at 30% 30%, #FFE9A8, #E8B85A 50%, #B87A00); }
        .earth { width:56px; height:56px; background: radial-gradient(circle at 30% 30%, #7ED0FF, #2E86FF 40%, #1A5A00 60%, #2E86FF); }
        .mars { width:50px; height:50px; background: radial-gradient(circle at 30% 30%, #FF9A6A, #D63A00 60%, #8A1A00); }
        .jupiter { width:78px; height:78px; background: repeating-linear-gradient(180deg, #F5D5A0 0 8px, #E8A87A 8px 14px, #FFF3D0 14px 20px, #C87A3A 20px 26px); }
        .saturn-wrap { position:relative; width:78px; height:78px; display:flex; align-items:center; justify-content:center; }
        .saturn { width:62px; height:62px; background: radial-gradient(circle at 30% 30%, #FFF0B0, #E8C97A 60%, #A87A00); }
        .saturn-ring { position:absolute; width:92px; height:22px; border:3px solid #E8D9A0; border-radius:50%; transform: rotate(-18deg); }
        .uranus-wrap { position:relative; width:68px; height:68px; display:flex; align-items:center; justify-content:center; }
        .uranus { width:56px; height:56px; background: radial-gradient(circle at 30% 30%, #B0F0FF, #4AD0E8 60%, #1A8AB0); }
        .uranus-ring { position:absolute; width:78px; height:16px; border:2px solid rgba(255,255,255,0.6); border-radius:50%; transform: rotate(-12deg); }
        .neptune { width:62px; height:62px; background: radial-gradient(circle at 30% 30%, #6A9DFF, #1A3AD0 60%, #0A1A80); }
        </style>
        <div class="nasa-box">
          <div class="nasa-title">SUKUN ORBIT</div>
          <div class="nasa-sub">Track the Space Station. Explore Your World.</div>
          <div class="solar">
            <div class="sun-big"></div>
            <div class="planet-row" style="top:8px;"><div class="planet-label">Neptune<span>164.8 Years</span></div><div class="line-dot"></div><div class="ball neptune"></div></div>
            <div class="planet-row" style="top:82px;"><div class="planet-label">Uranus<span>84 Years</span></div><div class="line-dot"></div><div class="uranus-wrap"><div class="uranus-ring"></div><div class="ball uranus"></div></div></div>
            <div class="planet-row" style="top:156px;"><div class="planet-label">Saturn<span>29.45 Years</span></div><div class="line-dot"></div><div class="saturn-wrap"><div class="saturn-ring"></div><div class="ball saturn"></div></div></div>
            <div class="planet-row" style="top:240px;"><div class="planet-label">Jupiter<span>11.86 Years</span></div><div class="line-dot"></div><div class="ball jupiter"></div></div>
            <div class="planet-row" style="top:330px;"><div class="planet-label">Mars<span>687 Days</span></div><div class="line-dot"></div><div class="ball mars"></div></div>
            <div class="planet-row" style="top:396px;"><div class="planet-label">Earth<span>365 Days</span></div><div class="line-dot"></div><div class="ball earth"></div></div>
            <div class="planet-row" style="top:468px;"><div class="planet-label">Venus<span>225 Days</span></div><div class="line-dot"></div><div class="ball venus"></div></div>
            <div class="planet-row" style="top:532px;"><div class="planet-label">Mercury<span>88 Days</span></div><div class="line-dot"></div><div class="ball mercury"></div></div>
          </div>
          <div style="text-align:center; color:#FFD700; font-size:11px;">Made in Osogbo, Nigeria - For The Whole World</div>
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
# ================= END PART 1 =================


# ================= PART 2: REAL ACCOUNT + DASHBOARD =================
# This replaces the Test Mode in Part 1 with real Signup/Login using Gmail Code
 
import streamlit as st
import random
import smtplib
import time
from email.mime.text import MIMEText

st.set_page_config(page_title="SUKUN ORBIT", page_icon="🛰️", layout="centered")

# ---------- EMAIL FUNCTION (REAL) ----------
def send_code_email(to_email, code):
    try:
        user = st.secrets["EMAIL_USER"]
        password = st.secrets["EMAIL_PASS"]
        msg = MIMEText(f"Your SUKUN ORBIT verification code is: {code}\n\nDo not share this code with anyone. It expires in 10 minutes.")
        msg["Subject"] = "Your SUKUN ORBIT Verification Code"
        msg["From"] = user
        msg["To"] = to_email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(user, password)
            server.send_message(msg)
        return True
    except Exception as e:
        st.error(f"Email failed: {e}")
        return False

# ---------- SESSION ----------
if "users" not in st.session_state:
    st.session_state.users = {}  # {email: {"name":..., "password":...}}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = None
if "pending_code" not in st.session_state:
    st.session_state.pending_code = None
if "pending_email" not in st.session_state:
    st.session_state.pending_email = None
if "pending_name" not in st.session_state:
    st.session_state.pending_name = ""
if "pending_password" not in st.session_state:
    st.session_state.pending_password = ""
if "pending_mode" not in st.session_state:
    st.session_state.pending_mode = "signup"

# ---------- LOGGED IN SCREEN ----------
if st.session_state.logged_in:
    email = st.session_state.logged_in
    name = st.session_state.users.get(email, {}).get("name", "User")
    st.success(f"Welcome back, {name}! 🛰️")
    st.title("SUKUN ORBIT - Dashboard")
    st.write(f"Logged in as: **{email}**")
    st.write("Your SUKUN ORBIT account is working. You can add your features here.")
    if st.button("Log Out", use_container_width=True):
        st.session_state.logged_in = None
        st.rerun()
    st.stop()

# ---------- LOGIN / SIGNUP SCREEN ----------
st.title("🛰️ SUKUN ORBIT")
st.caption("Welcome to the future. Sign up or log in to continue.")

tab1, tab2 = st.tabs(["Sign Up", "Log In"])

# ===== SIGN UP =====
with tab1:
    st.subheader("Create Account")
    name_in = st.text_input("Full Name", key="su_name")
    email_in = st.text_input("Email Address", key="su_email").strip().lower()
    pass_in = st.text_input("Create Password", type="password", key="su_pass")

    if st.button("Send Verification Code", key="su_send", use_container_width=True):
        if not name_in or not email_in or not pass_in:
            st.warning("Please fill name, email and password.")
        elif email_in in st.session_state.users:
            st.warning("This email already has an account. Please Log In.")
        else:
            code = str(random.randint(100000, 999999))
            if send_code_email(email_in, code):
                st.session_state.pending_code = code
                st.session_state.pending_email = email_in
                st.session_state.pending_name = name_in
                st.session_state.pending_password = pass_in
                st.session_state.pending_mode = "signup"
                st.success(f"Code sent to {email_in}. Check inbox / Spam.")
                st.rerun()

    # Show verification box only after code is sent for signup
    if st.session_state.pending_code and st.session_state.pending_mode == "signup":
        st.divider()
        st.write(f"Enter the 6-digit code sent to **{st.session_state.pending_email}**")
        code_in = st.text_input("Verification Code", key="su_code", max_chars=6)
        if st.button("Verify & Create Account", key="su_verify", use_container_width=True):
            if code_in.strip() == str(st.session_state.pending_code):
                st.session_state.users[st.session_state.pending_email] = {
                    "name": st.session_state.pending_name,
                    "password": st.session_state.pending_password
                }
                st.session_state.logged_in = st.session_state.pending_email
                st.session_state.pending_code = None
                st.success("Account created! Welcome to SUKUN ORBIT 🎉")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Wrong code. Try again.")

# ===== LOG IN =====
with tab2:
    st.subheader("Welcome Back")
    email_in2 = st.text_input("Email Address", key="li_email").strip().lower()
    pass_in2 = st.text_input("Password", type="password", key="li_pass")

    if st.button("Send Login Code", key="li_send", use_container_width=True):
        if not email_in2 or not pass_in2:
            st.warning("Please enter email and password.")
        elif email_in2 not in st.session_state.users:
            st.warning("No account for this email. Please Sign Up first.")
        elif st.session_state.users[email_in2]["password"] != pass_in2:
            st.error("Wrong password.")
        else:
            code = str(random.randint(100000, 999999))
            if send_code_email(email_in2, code):
                st.session_state.pending_code = code
                st.session_state.pending_email = email_in2
                st.session_state.pending_mode = "login"
                st.success(f"Login code sent to {email_in2}. Check inbox / Spam.")
                st.rerun()

    if st.session_state.pending_code and st.session_state.pending_mode == "login":
        st.divider()
        st.write(f"Enter the 6-digit code sent to **{st.session_state.pending_email}**")
        code_in2 = st.text_input("Login Code", key="li_code", max_chars=6)
        if st.button("Verify & Log In", key="li_verify", use_container_width=True):
            if code_in2.strip() == str(st.session_state.pending_code):
                st.session_state.logged_in = st.session_state.pending_email
                st.session_state.pending_code = None
                st.success("Logged in!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Wrong code. Try again.")
# ================= END PART 2 =================



# ================= PART 3: MEASURE LAND - PLOTS FIRST =================
if st.session_state.page == "Measure":
    st.header("📍 Measure Land - Plots First")
    st.write("Walk to each corner of your land. Tap to add point. Or type GPS from your phone.")

    if not st.session_state.pro and st.session_state.free_measures_left <= 0:
        st.error("🔒 You used your FREE 1 Measure.")
        st.write("To measure more land, go PRO - ₦1,500 for EVERYTHING.")
        if st.button("Unlock PRO (Test Mode)"):
            st.session_state.pro = True
            if st.session_state.user_email in st.session_state.users_db:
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

        # MAP - FIXED: Real streets + blue land + small yellow dots (NOT red flower, NOT black)
        try:
            import pydeck as pdk
            import pandas as pd
            pts = st.session_state.measure_points
            df = pd.DataFrame(pts, columns=["lat", "lon"])
            polygon_data = [{"polygon": [[lo, la] for la, lo in pts + [pts[0]]]}] if len(pts) >= 3 else []
            layers = [
                pdk.Layer("ScatterplotLayer", data=df, get_position=["lon", "lat"], get_radius=5, get_color=[255, 215, 0], pickable=True),
            ]
            if polygon_data:
                layers.append(pdk.Layer("PolygonLayer", data=polygon_data, get_polygon="polygon", get_fill_color=[46, 134, 255, 80], get_line_color=[255, 215, 0], get_line_width=3))
            view = pdk.ViewState(latitude=sum([p[0] for p in pts])/len(pts), longitude=sum([p[1] for p in pts])/len(pts), zoom=16, pitch=0)
            st.pydeck_chart(pdk.Deck(layers=layers, initial_view_state=view, map_style=None))
            st.caption("Yellow dots = Your corners. Blue shape = Your land.")
        except Exception as e:
            st.write(f"Map preview loading... {e}")

    if len(st.session_state.measure_points) >= 3:
        if st.button("CALCULATE MY LAND SIZE", type="primary"):
            pts = st.session_state.measure_points
            R = 6371000
            lat0 = math.radians(pts[0][0])
            x = []
            y = []
            for la, lo in pts:
                x.append(math.radians(lo) * R * math.cos(lat0))
                y.append(math.radians(la) * R)
            area = 0
            n = len(pts)
            for i in range(n):
                j = (i+1) % n
                area += x[i]*y[j] - x[j]*y[i]
            area_sqm = abs(area) / 2
            plots = area_sqm / 450
            acres = area_sqm / 4046.86
            hectares = area_sqm / 10000
            st.markdown("---")
            st.markdown("### 📐 YOUR LAND RESULT")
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
            if not st.session_state.pro:
                st.session_state.free_measures_left = 0
                if st.session_state.user_email and st.session_state.user_email in st.session_state.users_db:
                    st.session_state.users_db[st.session_state.user_email]["free_measures"] = 0
                st.warning("FREE measure used. Next measure needs PRO ₦1,500.")
    elif len(st.session_state.measure_points) > 0:
        st.warning("Add at least 3 corners to calculate. A land needs at least 3 corners.")

    if st.button("Back to Home"):
        st.session_state.page = "Home"
        st.rerun()
    st.stop()
# ================= END PART 3 =================
