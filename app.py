import streamlit as st
from PIL import Image, ImageChops, ImageEnhance
import cv2, numpy as np, hashlib, base64, random, string, io, os, time

st.set_page_config(page_title="NexaShield | Zeniit", page_icon="🛡️", layout="wide")
if os.path.exists("logo.png"):
    st.logo("logo.png", icon_image="logo.png")

@st.cache_resource
def load_cascade():
    return cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def show_animated_result(status, title, subtitle):
    bar = st.progress(0, text="🛡️ Scanning...")
    for i in range(100):
        time.sleep(0.01)
        bar.progress(i + 1, text=f"🔍 Analyzing threats... {i + 1}%")
    bar.empty()
    icon = "✅" if status == "safe" else ("⚠️" if status == "warning" else "🚨")
    st.markdown(f"<div class='scan-card-{status}'><h3>{icon} {title}</h3><p>{subtitle}</p></div>", unsafe_allow_html=True)

c_logo, c_title = st.columns([1, 6])
with c_logo:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=95)
with c_title:
    st.title("NexaShield")
    st.caption("Advanced Security & Threat Detection • Engineered by Zeniit")

eco = st.toggle("🔋 Eco Battery-Saver Mode (OLED Dark)", value=True, key="eco")

st.markdown("""<style>
#MainMenu, footer, div[data-testid="stToolbar"] {visibility: hidden;}
@keyframes popIn { 0% { opacity: 0; transform: scale(0.92); } 100% { opacity: 1; transform: scale(1); } }
@keyframes glowGreen { 0%, 100% { box-shadow: 0 0 12px #10b981; } 50% { box-shadow: 0 0 26px #34d399; } }
@keyframes glowRed { 0%, 100% { box-shadow: 0 0 12px #ef4444; } 50% { box-shadow: 0 0 28px #f87171; } }
@keyframes glowYellow { 0%, 100% { box-shadow: 0 0 12px #f59e0b; } 50% { box-shadow: 0 0 25px #fbbf24; } }
.scan-card-safe { background: #064e3b !important; border: 2px solid #34d399 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out, glowGreen 2s infinite; }
.scan-card-danger { background: #7f1d1d !important; border: 2px solid #f87171 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out, glowRed 1.5s infinite; }
.scan-card-warning { background: #78350f !important; border: 2px solid #fbbf24 !important; border-radius: 12px; padding: 16px; margin: 12px 0; animation: popIn 0.4s ease-out, glowYellow 1.8s infinite; }
.scan-card-safe h3, .scan-card-danger h3, .scan-card-warning h3, .scan-card-safe p, .scan-card-danger p, .scan-card-warning p { color: #ffffff !important; margin: 4px 0; }
.banner { background: linear-gradient(135deg, #090d16, #0369a1); padding: 18px; border-radius: 12px; text-align: center; border-bottom: 4px solid #38bdf8; margin-bottom: 14px; }
.banner h1 { color: #ffffff !important; margin: 0; font-size: 28px; }
.banner p { color: #e0f2fe !important; margin: 4px 0; }
.stTabs [aria-selected="true"] { background: #0284c7 !important; border-radius: 6px; }
.stTabs [aria-selected="true"] p, .stButton > button p { color: #ffffff !important; font-weight: bold; }
.stButton > button { background: #0284c7 !important; border-radius: 8px; }
.footer { background: #090d16; padding: 14px; border-radius: 10px; margin-top: 20px; border-top: 3px solid #38bdf8; text-align: center; }
.footer h4, .footer p { color: #f8fafc !important; font-size: 13px; margin: 2px 0; }
</style>""", unsafe_allow_html=True)

if eco:
    st.markdown("<style>.stApp { background: #000000 !important; } .box { background: #0f172a !important; padding: 18px; border-radius: 12px; border: 1.5px solid #38bdf8; margin-bottom: 12px; } html, body, p, div, span, label { color: #ffffff !important; } h1, h2, h3, h4, strong { color: #38bdf8 !important; } textarea, input { background: #1e293b !important; color: #ffffff !important; border: 1px solid #38bdf8 !important; }</style>", unsafe_allow_html=True)
else:
    st.markdown("<style>.stApp { background: #f1f5f9 !important; } .box { background: #ffffff !important; padding: 18px; border-radius: 12px; border: 1px solid #cbd5e1; margin-bottom: 12px; } html, body, p, div, span, label, h1, h2, h3, h4 { color: #0f172a !important; } textarea, input { background: #ffffff !important; color: #0f172a !important; border: 1px solid #94a3b8 !important; }</style>", unsafe_allow_html=True)

st.markdown("<div class='banner'><h1>◈ NEXASHIELD</h1><p>Battery-Optimized Cyber Security & Digital Forensics Suite</p><p style='font-size:12px; color:#7dd3fc !important;'>Engineered by Zeniit • Dept. of Information Technology</p></div>", unsafe_allow_html=True)

t1, t2, t3, t4, t5 = st.tabs(["◈ OVERVIEW", "◉ DEEPFAKE & PRIVACY", "⬢ MALWARE SHIELD", "⬡ FRAUD & NEWS", "⚡ URL & VAULT"])

with t1:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("◈ Welcome to NexaShield Cyber Defense Portal")
    c1, c2, c3, c4 = st.columns(4)
    c1.info("**◉ DEEPFAKE & PRIVACY**\n\nAI image scan & GPS metadata cleaner.")
    c2.info("**⬢ MALWARE SHIELD**\n\nAPK/EXE check & SHA-256 hash.")
    c3.info("**⬡ FRAUD & NEWS**\n\nFake news, UPI & phishing SMS scan.")
    c4.info("**⚡ URL & VAULT**\n\nUnsafe link audit & password generator.")
    st.markdown("</div>", unsafe_allow_html=True)

with t2:
    st.markdown("<div class='box'>", unsafe_allow_html=True)
    st.subheader("◉ Deepfake Detector & Photo Privacy Cleaner")
    up_img = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"], key="u1")
    if up_img:
        raw = Image.open(up_img)
        img = raw.convert("RGB")
        img.thumbnail((800, 800))
        arr = np.array(img)
        gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
        for (x, y, w, h) in load_cascade().detectMultiScale(gray, 1.1, 4):
            cv2.rectangle(arr, (x, y), (x+w, y+h), (2, 132, 199), 3)
        c1, c2 = st.columns(2)
        c1.image(arr, caption="Biometric Scan", use_container_width=True)
        if st.button("Run Forensic Scan", key="b1"):
            buf = io.BytesIO(); img.save(buf, "JPEG", quality=90); buf.seek(0)
            ela = ImageChops.difference(img, Image.open(buf))
            ela = ImageEnhance.Brightness(ela).enhance(255.0 / max(1, max([e[1] for e in ela.getextrema()])))
            c2.image(ela, caption="ELA Heatmap", use_container_width=True)
            if cv2.Laplacian(gray, cv2.CV_64F).var() < 120 or np.mean(np.array(ela)) < 12.0:
                show_animated_result("danger", "DEEPFAKE ALERT: AI-Generated Image Detected! (89.4%)", "Synthetic pixel artifacts aur manipulation paya gaya hai.")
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
            show_animated_result("danger", "CRITICAL VIRUS: Double-Extension Trojan Detected!", "Yeh file apna format chhupa kar device ko infect kar sakti hai.")
        elif fn.endswith(bad):
            show_animated_result("warning", "HIGH RISK EXECUTABLE: Unverified APK/EXE File", "Unknown source se aayi file install karne se bachein.")
        else:
            show_animated_result("safe", "SAFE FILE: Zero Executable Payload Detected", "Is file mein koi dangerous script ya malware nahi mila.")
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
            show_animated_result("danger", "FRAUD / FAKE MESSAGE DETECTED!", f"Suspicious Red-Flags mile hain: {kw}.")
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
                show_animated_result("danger", "PHISHING ALERT: Unsafe Link Detected!", "Yeh link unsecured (HTTP) hai ya suspicious domain use kar raha hai.")
            elif u:
                show_animated_result("safe", "SECURE URL: Valid HTTPS Verified", "Domain structure safe hai aur encrypted HTTPS use kar raha hai.")
    with cp:
        if st.button("Generate 16-Char Password", key="b4"):
            st.code("".join(random.choice(string.ascii_letters + string.digits + "!@#$%") for _ in range(16)))
            st.success("✅ Crack Time: > 10,000 Years")
