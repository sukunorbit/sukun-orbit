--- START PART 1 ---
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

# --- PART 2 GOES HERE ---
# --- PART 3 GOES HERE ---
# --- PART 4 GOES HERE ---
# --- PART 5 GOES HERE ---
--- END PART 1 ---
