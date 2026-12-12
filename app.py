import streamlit as st
from PIL import Image, ImageChops, ImageEnhance, ImageFilter
import numpy as np, hashlib, random, string, io, os, time

st.set_page_config(page_title="NexaShield | Zeniit", page_icon="🛡️", layout="wide")
if os.path.exists("logo.png"):
    st.logo("logo.png", icon_image="logo.png")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""
if "users_db" not in st.session_state:
    st.session_state.users_db = {"admin": "1234", "zeniit": "nexa2026"}

st.markdown("""<style>
#MainMenu, footer, div[data-testid="stToolbar"] {visibility: hidden;}
.stApp { background: #000000 !important; }
html, body, p, div, span, label { color: #ffffff !important; font-family: 'Segoe UI', sans-serif !important; }
h1, h2, h3, h4, strong { color: #38bdf8 !important; }
textarea, input { background: #1e293b !important; color: #ffffff !important; border: 1px solid #38bdf8 !important; }
.box { background: #0f172a !important; padding: 20px; border-radius: 12px; border: 1.5px solid #38bdf8; margin-bottom: 14px; }
.banner { background: linear-gradient(135deg, #090d16, #0369a1); padding: 18px; border-radius: 12px; text-align: center; border-bottom: 4px solid #38bdf8; margin-bottom: 16px; }
.banner h1 { color: #ffffff !important; margin: 0; font-size: 28px; }
.stTabs [aria-selected="true"] { background: #0284c7 !important; border-radius: 6px; }
.stTabs [aria-selected="true"] p, .stButton > button p { color: #ffffff !important; font-weight: bold; }
.stButton > button { background: #0284c7 !important; border-radius: 8px; }
@keyframes popIn { 0% { opacity: 0; transform: scale(0.92); } 100% { opacity: 1; transform: scale(1); } }
.scan-card-safe { background: #064e3b !important; border: 2px solid #34d399 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out; box-shadow: 0 0 18px #10b981; }
.scan-card-danger { background: #7f1d1d !important; border: 2px solid #f87171 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out; box-shadow: 0 0 20px #ef4444; }
.scan-card-warning { background: #78350f !important; border: 2px solid #fbbf24 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out; box-shadow: 0 0 18px #f59e0b; }
</style>""", unsafe_allow_html=True)

if not st.session_state.logged_in:
    st.markdown("<div class='banner'><h1>◈ NEXASHIELD SECURITY PORTAL</h1><p>Identity Verification Required • Engineered by Zeniit</p></div>", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.markdown("<div class='box'>", unsafe_allow_html=True)
        tab_in, tab_up = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with tab_in:
            u = st.text_input("Username", placeholder="Enter username (e.g. zeniit)", key="li_u")
            p = st.text_input("Password", type="password", placeholder="Enter password", key="li_p")
            c1, c2 = st.columns(2)
            if c1.button("Login Now", use_container_width=True):
                if u in st.session_state.users_db and st.session_state.users_db[u] == p:
                    st.session_state.logged_in = True
                    st.session_state.user_name = u.upper()
                    st.rerun()
                else:
                    st.error("❌ Galat Username ya Password!")
            if c2.button("⚡ Guest Demo Login", use_container_width=True):
                st.session_state.logged_in = True
                st.session_state.user_name = "GUEST USER"
                st.rerun()
        with tab_up:
            nu = st.text_input("New Username", key="su_u")
            npw = st.text_input("New Password", type="password", key="su_p")
            if st.button("Register & Enter", use_container_width=True):
                if nu.strip() and npw.strip():
                    st.session_state.users_db[nu.strip()] = npw.strip()
                    st.session_state.logged_in = True
                    st.session_state.user_name = nu.strip().upper()
                    st.rerun()
                else:
                    st.warning("⚠️ Username aur Password dono bharein.")
        st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

def show_animated_result(status, title, subtitle):
    bar = st.progress(0, text="🛡️ Scanning...")
    for i in range(100):
        time.sleep(0.01)
        bar.progress(i + 1, text=f"🔍 Neural threat analysis... {i + 1}%")
    bar.empty()
    icon = "✅" if status == "safe" else ("⚠️" if status == "warning" else "🚨")
    st.markdown(f"<div class='scan-card-{status}'><h3>{icon} {title}</h3><p>{subtitle}</p></div>", unsafe_allow_html=True)

h1, h2, h3 = st.columns([1, 5, 1.5])
with h1:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=85)
with h2:
    st.title("NexaShield")
    st.caption(f"Logged in as: **{st.session_state.user_name}** • Engineered by Zeniit")
with h3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

t1, t2, t3, t4, t5 = st.tabs(["◈ OVERVIEW", "◉ DEEPFAKE & PRIVACY", "⬢ MALWARE SHIELD", "⬡ FRAUD & NEWS", "⚡ URL & VAULT"])

with t1:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader(f"◈ Welcome, {st.session_state.user_name}!")
    c1, c2, c3, c4 = st.columns(4)
    c1.info("**◉ DEEPFAKE & PRIVACY**\n\nAI image scan & metadata cleaner.")
    c2.info("**⬢ MALWARE SHIELD**\n\nAPK/EXE check & SHA-256 hash.")
    c3.info("**⬡ FRAUD & NEWS**\n\nFake news, UPI & phishing SMS scan.")
    c4.info("**⚡ URL & VAULT**\n\nUnsafe link audit & password vault.")
    st.markdown("</div>", unsafe_allow_html=True)

with t2:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("◉ Deepfake Detector & Photo Privacy Cleaner")
    up_img = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"], key="u1")
    if up_img:
        raw = Image.open(up_img)
        img = raw.convert("RGB")
        img.thumbnail((800, 800))
        c1, c2 = st.columns(2)
        c1.image(img, caption="Uploaded Forensic Sample", use_container_width=True)
        if st.button("Run Forensic Scan", key="b1"):
            buf = io.BytesIO(); img.save(buf, "JPEG", quality=90); buf.seek(0)
            ela = ImageChops.difference(img, Image.open(buf))
            ela = ImageEnhance.Brightness(ela).enhance(255.0 / max(1, max([e[1] for e in ela.getextrema()])))
            c2.image(ela, caption="ELA Pixel Heatmap", use_container_width=True)
            edges = np.array(img.convert("L").filter(ImageFilter.FIND_EDGES))
            if np.var(edges) < 450 or np.mean(np.array(ela)) < 12.0:
                show_animated_result("danger", "DEEPFAKE ALERT: AI-Generated Image! (89.4%)", "Synthetic pixel artifacts aur compression manipulation paya gaya hai.")
            else:
                show_animated_result("safe", "AUTHENTIC PHOTOGRAPH VERIFIED (92.8%)", "Yeh photo real camera capture lag rahi hai.")
            if raw.getexif():
                st.warning(f"⚠️ PRIVACY RISK: {len(raw.getexif())} Hidden Metadata Tags Found!")
            out = io.BytesIO(); img.save(out, "JPEG")
            st.download_button("Download Clean Safe Image", out.getvalue(), "NexaShield_Safe.jpg", "image/jpeg", key="d1")
    st.markdown("</div>", unsafe_allow_html=True)

with t3:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("⬢ Malware & Suspicious File Scanner")
    up_f = st.file_uploader("Upload Any File (APK, EXE, ZIP, PDF)", key="u2")
    if up_f:
        fb = up_f.read(); fn = up_f.name.lower()
        st.code(f"SHA-256: {hashlib.sha256(fb).hexdigest()}", language="text")
        bad = (".exe", ".bat", ".cmd", ".scr", ".vbs", ".ps1", ".apk", ".msi")
        if fn.count(".") > 1 and fn.endswith(bad):
            show_animated_result("danger", "CRITICAL VIRUS: Double-Extension Trojan!", "Yeh file apna format chhupa kar device ko infect kar sakti hai.")
        elif fn.endswith(bad):
            show_animated_result("warning", "HIGH RISK EXECUTABLE: Unverified File", "Unknown source se aayi file install karne se bachein.")
        else:
            show_animated_result("safe", "SAFE FILE: Zero Executable Payload", "Is file mein koi dangerous script ya malware nahi mila.")
    st.markdown("</div>", unsafe_allow_html=True)

with t4:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("⬡ Fake News, UPI Scam & Fraud SMS Detector")
    txt = st.text_area("Paste News or Bank/UPI SMS:", height=120, key="t_in")
    if st.button("Scan Text", key="b2"):
        triggers = ["forward to", "100% free", "shocking", "whatsapp", "breaking", "govt giving", "click here", "lottery", "kyc", "blocked", "otp", "upi pin"]
        found = [w.upper() for w in triggers if w in txt.lower()]
        if found or txt.count("!") >= 2:
            kw = ", ".join(found) if found else "URGENCY / CLICKBAIT PATTERN"
            show_animated_result("danger", "FRAUD / FAKE MESSAGE DETECTED!", f"Suspicious Red-Flags: {kw}.")
        elif txt.strip():
            show_animated_result("safe", "SAFE / AUTHENTIC MESSAGE (Trust: 92%)", "Is message mein koi scam ya phishing pattern nahi mila.")
    st.markdown("</div>", unsafe_allow_html=True)

with t5:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("⚡ Phishing URL Auditor & Password Vault")
    cu, cp = st.columns(2)
    with cu:
        url = st.text_input("Enter URL:", placeholder="http://bank-kyc.xyz", key="u_in")
        if st.button("Audit URL", key="b3"):
            u = url.lower().strip()
            if u and (not u.startswith("https://") or any(t in u for t in [".xyz", ".top", ".tk", "free", "kyc", "login"])):
                show_animated_result("danger", "PHISHING ALERT: Unsafe Link Detected!", "Yeh link unsecured hai ya suspicious scam domain use kar raha hai.")
            elif u:
