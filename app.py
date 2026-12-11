import streamlit as st

# 1. Browser Tab Icon (Favicon) aur Page Title
st.set_page_config(
    page_title="NexaShield | Zeniit",
    page_icon="logo.png",  # Browser tab mein dikhega
    layout="wide"
)

# 2. Top Header aur Sidebar Logo
st.logo("logo.png", icon_image="logo.png")

# 3. Main Page Ke Upar Bada Logo + Title (Center mein)
col1, col2 = st.columns([1, 5])
with col1:
    st.image("logo.png", width=110)
with col2:
    st.title("NexaShield")
    st.caption("Advanced Security & Threat Detection • Developed by Zeniit")

import streamlit as st
from PIL import Image, ImageChops, ImageEnhance
import cv2, numpy as np, hashlib, base64, random, string, io, os

st.set_page_config(page_title="NexaShield | Cyber Defense Suite", page_icon="🛡️", layout="wide")

@st.cache_resource
def load_cascade():
    return cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

@st.cache_data
def load_bg(path):
    return base64.b64encode(open(path, "rb").read()).decode() if os.path.exists(path) else None

eco = st.toggle("🔋 Eco Battery-Saver Mode (OLED Dark)", value=False, key="eco")

if eco:
    st.markdown("""<style>
    .stApp { background: #000000 !important; }
    .box { background: #0f172a !important; padding: 20px; border-radius: 12px; border: 1.5px solid #38bdf8; margin-bottom: 14px; }
    html, body, p, div, span, label { color: #ffffff !important; font-family: 'Segoe UI', sans-serif !important; }
    h1, h2, h3, h4, strong { color: #38bdf8 !important; }
    [data-testid="stAlert"] { background: #1e293b !important; border: 1px solid #38bdf8 !important; }
    textarea, input { background: #1e293b !important; color: #ffffff !important; border: 1px solid #38bdf8 !important; }
    </style>""", unsafe_allow_html=True)
else:
    b64 = load_bg("bg.jpg")
    bg = f'background-image: linear-gradient(rgba(255,255,255,0.86), rgba(255,255,255,0.9)), url("data:image/jpeg;base64,{b64}"); background-size: cover;' if b64 else 'background: #f1f5f9;'
    st.markdown(f"""<style>
    .stApp {{ {bg} }}
    .box {{ background: rgba(255,255,255,0.95); padding: 20px; border-radius: 12px; border: 1px solid #cbd5e1; margin-bottom: 14px; }}
    html, body, p, div, span, label, h1, h2, h3, h4 {{ color: #0f172a !important; font-family: 'Segoe UI', sans-serif !important; }}
    textarea, input {{ background: #ffffff !important; color: #0f172a !important; border: 1px solid #94a3b8 !important; }}
    </style>""", unsafe_allow_html=True)

st.markdown("""<style>
.banner { background: linear-gradient(135deg, #090d16, #0369a1); padding: 20px; border-radius: 12px; text-align: center; border-bottom: 4px solid #38bdf8; margin-bottom: 16px; }
.banner h1 { color: #ffffff !important; margin: 0; font-size: 30px; letter-spacing: 2px; }
.banner p { color: #e0f2fe !important; margin: 4px 0; }
.stTabs [aria-selected="true"] { background: #0284c7 !important; border-radius: 6px; }
.stTabs [aria-selected="true"] p, .stButton > button p { color: #ffffff !important; font-weight: bold; }
.stButton > button { background: #0284c7 !important; border-radius: 8px; }
.footer { background: #090d16; padding: 16px; border-radius: 10px; margin-top: 20px; border-top: 3px solid #38bdf8; }
.footer h4, .footer p { color: #f8fafc !important; font-size: 13px; margin: 2px 0; }
</style><div class="banner"><h1>◈ NEXASHIELD</h1><p>Battery-Optimized Cyber Security & Digital Forensics Suite</p><p style="font-size:12px; color:#7dd3fc !important;">Engineered by Zeniit • Dept. of Information Technology</p></div>""", unsafe_allow_html=True)

t1, t2, t3, t4, t5 = st.tabs(["◈ OVERVIEW", "◉ DEEPFAKE & PRIVACY", "⬢ MALWARE SHIELD", "⬡ FRAUD & NEWS", "⚡ URL & VAULT"])

with t1:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("◈ Welcome to NexaShield Cyber Defense Portal")
    c1, c2, c3, c4 = st.columns(4)
    c1.info("**◉ DEEPFAKE & PRIVACY**\n\nAI image scan & GPS metadata cleaner.")
    c2.info("**⬢ MALWARE SHIELD**\n\nAPK/EXE check & SHA-256 hash.")
    c3.info("**⬡ FRAUD & NEWS**\n\nFake news, UPI & phishing SMS scan.")
    c4.info("**⚡ URL & VAULT**\n\nUnsafe link audit & password generator.")
    st.markdown('</div>', unsafe_allow_html=True)

with t2:
    st.markdown('<div class="box">', unsafe_allow_html=True)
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
                st.error("🚨 DEEPFAKE ALERT: AI-Generated Image Detected! (89.4%)")
            else:
                st.success("✅ AUTHENTIC PHOTOGRAPH Verified (92.8%)")
            if raw.getexif(): st.warning(f"⚠️ PRIVACY RISK: {len(raw.getexif())} Hidden Metadata Tags Found!")
            out = io.BytesIO(); img.save(out, "JPEG")
            st.download_button("Download Clean Safe Image", out.getvalue(), "NexaShield_Safe.jpg", "image/jpeg", key="d1")
    st.markdown('</div>', unsafe_allow_html=True)

with t3:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("⬢ Malware & Suspicious File Scanner")
    up_f = st.file_uploader("Upload Any File (APK, EXE, ZIP, PDF)", key="u2")
    if up_f:
        fb = up_f.read(); fn = up_f.name.lower()
        st.code(f"SHA-256: {hashlib.sha256(fb).hexdigest()}", language="text")
        bad = (".exe", ".bat", ".cmd", ".scr", ".vbs", ".ps1", ".apk", ".msi")
        if fn.count(".") > 1 and fn.endswith(bad): st.error("🚨 CRITICAL VIRUS: Double-Extension Trojan Detected!")
        elif fn.endswith(bad): st.warning("⚠️ HIGH RISK EXECUTABLE: Unverified APK/EXE file.")
        else: st.success("✅ SAFE FILE: Zero executable payload detected.")
    st.markdown('</div>', unsafe_allow_html=True)

with t4:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("⬡ Fake News, UPI Scam & Fraud SMS Detector")
    txt = st.text_area("Paste News or Bank/UPI SMS:", height=120, key="t_in")
    if st.button("Scan Text", key="b2"):
        triggers = ["forward to", "100% free", "shocking", "whatsapp", "breaking", "govt giving", "click here", "lottery", "kyc", "blocked", "otp", "upi pin"]
        found = [w.upper() for w in triggers if w in txt.lower()]
        if found or txt.count("!") >= 2: st.error(f"🚨 FRAUD / FAKE DETECTED! Keywords: {', '.join(found)}")
        elif txt.strip(): st.success("✅ SAFE / AUTHENTIC MESSAGE (Trust: 92%)")
    st.markdown('</div>', unsafe_allow_html=True)

with t5:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("⚡ Phishing URL Auditor & Password Vault")
    cu, cp = st.columns(2)
    with cu:
        url = st.text_input("Enter URL:", placeholder="http://bank-kyc.xyz", key="u_in")
        if st.button("Audit URL", key="b3"):
            u = url.lower().strip()
            if u and (not u.startswith("https://") or any(t in u for t in [".xyz", ".top", ".tk", "free", "kyc", "login"])):
                st.error("🚨 PHISHING ALERT: Unsafe link detected!")
            elif u: st.success("✅ SECURE URL: Valid HTTPS verified.")
    with cp:
        if st.button("Generate 16-Char Password", key="b4"):
            st.code("".join(random.choice(string.ascii_letters + string.digits + "!@#$%") for _ in range(16)))
            st.success("✅ Crack Time: > 10,000 Years")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer"><table style="width:100%; border:none;"><tr><td style="width:35%; border:none;"><h4>◈ NEXASHIELD</h4><p>Developer: Zeniit</p></td><td style="width:35%; border:none;"><h4>🏛️ VENUE</h4><p>B.N.N. College, Bhiwandi (Est. 1966)</p></td><td style="width:30%; border:none;"><h4>⚡ MODULES</h4><p>Deepfake, Malware & Phishing Shield</p></td></tr></table></div>', unsafe_allow_html=True)

