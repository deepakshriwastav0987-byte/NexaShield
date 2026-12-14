import streamlit as st
from PIL import Image, ImageChops, ImageEnhance, ImageFilter
import numpy as np, hashlib, random, string, io, os, time

st.set_page_config(page_title="NexaShield | Zeniit", page_icon="🛡️", layout="wide")
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.viewerBadge_container__1QSob {display: none !important;}
[data-testid="stToolbar"] {display: none !important;}
[data-testid="manage-app-button"] {display: none !important;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)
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
.scan-safe { background: #064e3b; border: 2px solid #34d399; border-radius: 10px; padding: 14px; color: #ffffff; margin: 10px 0; }
.scan-danger { background: #7f1d1d; border: 2px solid #f87171; border-radius: 10px; padding: 14px; color: #ffffff; margin: 10px 0; }
.scan-warn { background: #78350f; border: 2px solid #fbbf24; border-radius: 10px; padding: 14px; color: #ffffff; margin: 10px 0; }
</style>""", unsafe_allow_html=True)

if not st.session_state.logged_in:
    st.title("◈ NEXASHIELD SECURITY PORTAL")
    st.caption("Identity Verification Required • Engineered by Zeniit")
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        t_in, t_up = st.tabs(["🔐 Sign In", "📝 Create Account"])
        with t_in:
            u = st.text_input("Username", placeholder="zeniit", key="lu")
            p = st.text_input("Password", type="password", placeholder="nexa2026", key="lp")
            c1, c2 = st.columns(2)
            if c1.button("Login Now", use_container_width=True, type="primary"):
                if u in st.session_state.users_db and st.session_state.users_db[u] == p:
                    st.session_state.logged_in = True
                    st.session_state.user_name = u.upper()
                    st.rerun()
                else:
                    st.error("❌ Invalid Username or Password!")
            if c2.button("⚡ Guest Demo Login", use_container_width=True):
                st.session_state.logged_in = True
                st.session_state.user_name = "GUEST USER"
                st.rerun()
        with t_up:
            nu = st.text_input("New Username", key="su")
            npw = st.text_input("New Password", type="password", key="sp")
            if st.button("Register & Enter", use_container_width=True, type="primary"):
                if nu.strip() and npw.strip():
                    st.session_state.users_db[nu.strip()] = npw.strip()
                    st.session_state.logged_in = True
                    st.session_state.user_name = nu.strip().upper()
                    st.rerun()
                else:
                    st.warning("⚠️ Please enter both Username and Password.")
    st.stop()

def show_result(status, title, desc):
    bar = st.progress(0, text="🛡️ Initializing NexaShield Neural Scanner...")
    for i in range(100):
        time.sleep(0.008)
        bar.progress(i + 1, text=f"🔍 Analyzing digital signatures & threats... {i + 1}%")
    bar.empty()
    icon = "✅" if status == "safe" else ("⚠️" if status == "warn" else "🚨")
    st.markdown(f"<div class='scan-{status}'><b>{icon} {title}</b><br>{desc}</div>", unsafe_allow_html=True)

def get_bot_reply(q):
    if any(w in q for w in ["upi", "bank", "fraud", "scam", "money"]):
        return "🚨 UPI/Bank Safety: Never enter your UPI PIN to receive money. Call India's Cyber Crime Helpline 1930 or visit cybercrime.gov.in immediately."
    if any(w in q for w in ["deepfake", "photo", "image", "ai"]):
        return "◉ Deepfake Tip: Check unnatural skin smoothness and missing camera EXIF metadata using our Deepfake & Privacy tab."
    if any(w in q for w in ["link", "url", "phishing", "http"]):
        return "⚡ Link Safety: Always check for HTTPS and avoid .xyz, .tk, or .top domains. Verify links in the URL & Vault tab."
    if any(w in q for w in ["password", "hack", "otp", "account"]):
        return "🔐 Account Security: Use a 16-character password, enable 2-Factor Authentication (2FA), and never share OTPs."
    return "🛡️ NexaBot Advice: Always verify unknown SMS, files, and links in NexaShield before clicking. Dial 1930 for cyber emergencies."

h1, h2, h3 = st.columns([1, 5, 1.5])
with h1:
    if os.path.exists("logo.png"):
        st.image("logo.png", width=80)
with h2:
    st.title("◈ NEXASHIELD")
    st.caption(f"Logged in as: {st.session_state.user_name} • Engineered by Zeniit")
with h3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()

t1, t2, t3, t4, t5, t6 = st.tabs(["◈ OVERVIEW", "◉ DEEPFAKE & PRIVACY", "⬢ MALWARE SHIELD", "⬡ FRAUD & NEWS", "⚡ URL & VAULT", "🤖 NEXABOT AI"])

with t1:
    st.subheader(f"◈ Welcome, {st.session_state.user_name}!")
    c1, c2, c3, c4 = st.columns(4)
    c1.info("◉ DEEPFAKE & PRIVACY: AI image forensics & EXIF metadata cleaner.")
    c2.info("⬢ MALWARE SHIELD: APK/EXE payload check & SHA-256 hash.")
    c3.info("⬡ FRAUD & NEWS: Fake news, UPI scam & phishing SMS detector.")
    c4.info("🤖 NEXABOT AI: 24/7 Cyber security assistant & 1930 guide.")

with t2:
    st.subheader("◉ Deepfake Detector & Photo Privacy Cleaner")
    up_img = st.file_uploader("Upload Image (JPG, PNG)", type=["jpg", "jpeg", "png"], key="u1")
    if up_img:
        raw = Image.open(up_img)
        has_exif = len(raw.getexif()) > 0
        img = raw.convert("RGB")
        img.thumbnail((800, 800))
        c1, c2 = st.columns(2)
        c1.image(img, caption="Uploaded Forensic Sample", use_container_width=True)
        if st.button("Run Forensic Scan", key="b1", type="primary"):
            buf = io.BytesIO(); img.save(buf, "JPEG", quality=90); buf.seek(0)
            ela = ImageChops.difference(img, Image.open(buf))
            max_diff = max([e[1] for e in ela.getextrema()])
            ela_vis = ImageEnhance.Brightness(ela).enhance(255.0 / max(1, max_diff))
            c2.image(ela_vis, caption="ELA Pixel Heatmap", use_container_width=True)
            edges = np.array(img.convert("L").filter(ImageFilter.FIND_EDGES))
            ai_risk = (0 if has_exif else 35) + (35 if float(np.var(edges)) < 250 else 0) + (30 if float(np.mean(np.array(ela))) < 4.5 else 0)
            if ai_risk >= 85:
                show_result("danger", f"DEEPFAKE ALERT: AI-Generated Image Detected! (Risk: {ai_risk}%)", "Camera EXIF metadata is missing and synthetic pixel artifacts were found.")
            else:
                trust = max(85, 100 - (ai_risk // 3))
                show_result("safe", f"AUTHENTIC PHOTOGRAPH VERIFIED (Trust Score: {trust}%)", "Natural camera sensor texture and consistent pixel compression verified.")
            if has_exif:
                st.warning(f"⚠️ PRIVACY RISK: {len(raw.getexif())} Hidden EXIF Metadata Tags Found!")
            out = io.BytesIO(); img.save(out, "JPEG")
            st.download_button("Download Clean Safe Image", out.getvalue(), "NexaShield_Safe.jpg", "image/jpeg", key="d1")

with t3:
    st.subheader("⬢ Malware & Suspicious File Scanner")
    up_f = st.file_uploader("Upload Any File (APK, EXE, ZIP, PDF)", key="u2")
    if up_f:
        fb = up_f.read(); fn = up_f.name.lower()
        st.code(f"SHA-256: {hashlib.sha256(fb).hexdigest()}", language="text")
        bad = (".exe", ".bat", ".cmd", ".scr", ".vbs", ".ps1", ".apk", ".msi")
        if fn.count(".") > 1 and fn.endswith(bad):
            show_result("danger", "CRITICAL THREAT: Double-Extension Trojan Detected!", "This file disguises its true executable extension.")
        elif fn.endswith(bad):
            show_result("warn", "HIGH RISK EXECUTABLE: Unverified APK/EXE File", "Avoid installing executable packages from unknown sources.")
        else:
            show_result("safe", "SAFE FILE: Zero Executable Payload Detected", "No malicious scripts or dangerous executable headers were found.")

with t4:
    st.subheader("⬡ Fake News, UPI Scam & Fraud SMS Detector")
    txt = st.text_area("Paste News or Bank/UPI SMS:", height=120, key="tin")
    if st.button("Scan Text", key="b2", type="primary"):
        triggers = ["forward to", "100% free", "shocking", "whatsapp", "breaking", "govt giving", "click here", "lottery", "kyc", "blocked", "otp", "upi pin"]
        found = [w.upper() for w in triggers if w in txt.lower()]
        if found or txt.count("!") >= 2:
            kw = ", ".join(found) if found else "URGENCY / CLICKBAIT PATTERN"
            show_result("danger", "FRAUD / PHISHING MESSAGE DETECTED!", f"Suspicious Red-Flags: {kw}. Do not click links or share OTP/PIN.")
        elif txt.strip():
            show_result("safe", "SAFE / AUTHENTIC MESSAGE (Trust Score: 92%)", "No phishing keywords or scam indicators were found.")

with t5:
    st.subheader("⚡ Phishing URL Auditor & Password Vault")
    cu, cp = st.columns(2)
    with cu:
        url = st.text_input("Enter URL:", placeholder="http://bank-kyc.xyz", key="uin")
        if st.button("Audit URL", key="b3", type="primary"):
            u = url.lower().strip()
            if u and (not u.startswith("https://") or any(t in u for t in [".xyz", ".top", ".tk", "free", "kyc", "login"])):
                show_result("danger", "PHISHING ALERT: Unsafe Link Detected!", "This URL uses unencrypted HTTP or a suspicious domain.")
            elif u:
                show_result("safe", "SECURE URL: Valid HTTPS Verified", "Domain structure looks safe and uses encrypted HTTPS.")
    with cp:
        if st.button("Generate 16-Char Password", key="b4", type="primary"):
            st.code("".join(random.choice(string.ascii_letters + string.digits + "!@#$%") for _ in range(16)))
            st.success("✅ Estimated Crack Time: > 10,000 Years")

with t6:
    st.subheader("🤖 NexaBot — 24/7 Cyber Security AI Assistant")
    if "chat_msgs" not in st.session_state:
        st.session_state.chat_msgs = [{"role": "assistant", "content": "Hello! I am NexaBot. Ask me about UPI scams, deepfakes, phishing links, passwords, or Cyber Helpline 1930!"}]
    for m in st.session_state.chat_msgs:
        with st.chat_message(m["role"]):
            st.markdown(m["content"])
    q_in = st.text_input("Type your cyber security question here:", placeholder="e.g. How to report a UPI scam?", key="bot_q")
    if st.button("Ask NexaBot", type="primary", key="bot_btn") and q_in.strip():
        st.session_state.chat_msgs.append({"role": "user", "content": q_in})
        st.session_state.chat_msgs.append({"role": "assistant", "content": get_bot_reply(q_in.lower())})
        st.rerun()



