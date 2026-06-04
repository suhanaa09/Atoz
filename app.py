import streamlit as st
import datetime
import requests
import json

st.set_page_config(
    page_title="A to Z Forward | Global Logistics",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "chat_open" not in st.session_state:
    st.session_state.chat_open = False
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "👋 Hi! I'm ZAX, A to Z Forward's AI assistant.\n\nI can help with:\n• Tracking shipments\n• Getting quotes\n• Document requirements\n• Service information\n\nHow can I help you today?"}]
if "groq_key" not in st.session_state:
    st.session_state.groq_key = ""
if "key_activated" not in st.session_state:
    st.session_state.key_activated = False
if "quote_done" not in st.session_state:
    st.session_state.quote_done = False
if "contact_done" not in st.session_state:
    st.session_state.contact_done = False

SYSTEM_PROMPT = """You are ZAX, the AI logistics assistant for A to Z Forward — a professional global logistics company based in New Delhi, India. Services: Air Freight, Sea Freight, Road Transport, Warehousing, Customs Clearance. Phone: +91 98765 43210. Email: info@atozforward.com. Be professional, helpful, and concise (2-4 sentences max). For quotes collect: origin, destination, cargo type, weight, service type. For tracking ask for AWB/B/L number. Export docs: Commercial Invoice, Packing List, AWB, Certificate of Origin. Import docs: Commercial Invoice, Packing List, B/L, Import Declaration, Insurance Certificate. If uncertain say contact us directly."""

def get_ai_reply(messages, api_key):
    if not api_key:
        return "⚠️ Please enter your Groq API key to activate ZAX."
    try:
        payload = {
            "model": "llama-3.3-70b-versatile",
            "max_tokens": 400,
            "temperature": 0.5,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + messages[-12:]
        }
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
            json=payload, timeout=15
        )
        if r.status_code == 401:
            return "❌ Invalid API key. Please check and try again."
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        return "Sorry, having trouble right now. Please contact us at +91 98765 43210."

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800;900&family=Barlow:wght@300;400;500;600&display=swap');
*{box-sizing:border-box}
html,body,[data-testid="stApp"]{background:#07090F!important;color:#E8EAF2!important;font-family:'Barlow',sans-serif!important}
#MainMenu,footer,header{visibility:hidden}
.main .block-container{padding:0!important;max-width:100%!important}
section[data-testid="stSidebar"]{display:none}
:root{--or:#E8621A;--or2:#c4510f;--bg:#07090F;--bg2:#0E1118;--bg3:#13161F;--bg4:#181C27;--bd:#1F2436;--tx:#E8EAF2;--mt:#5A6070;--ff:'Barlow Condensed',sans-serif;--fb:'Barlow',sans-serif}
.nav{background:rgba(7,9,15,.97);backdrop-filter:blur(16px);border-bottom:1px solid var(--bd);padding:0 3rem;display:flex;align-items:center;justify-content:space-between;height:64px;position:sticky;top:0;z-index:100}
.nav-logo{font-family:var(--ff);font-size:1.6rem;font-weight:900;letter-spacing:1px;color:var(--tx)}
.nav-logo em{color:var(--or);font-style:normal}
.nav-links{display:flex;gap:2rem;align-items:center}
.nav-link{font-size:.75rem;font-weight:700;color:var(--mt);text-transform:uppercase;letter-spacing:1.5px}
.nav-link:hover{color:var(--or)}
.nav-cta{background:var(--or);color:#fff!important;padding:.45rem 1.2rem;border-radius:4px;font-weight:700}
.hero{min-height:90vh;background:var(--bg);position:relative;overflow:hidden;display:flex;align-items:center;padding:0 3rem}
.hero-grid{position:absolute;inset:0;background-image:linear-gradient(rgba(232,98,26,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(232,98,26,.035) 1px,transparent 1px);background-size:55px 55px;mask-image:radial-gradient(ellipse 75% 60% at 55% 50%,#000 30%,transparent 100%)}
.hero-glow{position:absolute;width:600px;height:600px;background:radial-gradient(circle,rgba(232,98,26,.1) 0%,transparent 65%);top:-80px;right:-60px;pointer-events:none}
.hero-glow2{position:absolute;width:380px;height:380px;background:radial-gradient(circle,rgba(56,120,210,.06) 0%,transparent 65%);bottom:40px;left:18%;pointer-events:none}
.hero-inner{position:relative;z-index:2;max-width:700px}
.badge{display:inline-flex;align-items:center;gap:.4rem;background:rgba(232,98,26,.1);border:1px solid rgba(232,98,26,.3);border-radius:100px;padding:.3rem .9rem;font-size:.72rem;font-weight:700;color:var(--or);text-transform:uppercase;letter-spacing:1.5px;margin-bottom:1.4rem}
.hero-title{font-family:var(--ff);font-size:clamp(3rem,6.5vw,5.8rem);font-weight:900;line-height:.92;text-transform:uppercase;letter-spacing:-1px;margin-bottom:1.3rem;color:var(--tx)}
.hero-title .or{color:var(--or)}
.hero-title .sk{-webkit-text-stroke:2px var(--or);color:transparent}
.hero-sub{font-size:1rem;color:var(--mt);line-height:1.75;max-width:520px;margin-bottom:2.2rem}
.htbtn{display:inline-block;background:var(--or);color:#fff;padding:.85rem 2rem;font-family:var(--ff);font-size:.95rem;font-weight:800;letter-spacing:1px;text-transform:uppercase;border-radius:4px;margin-right:.8rem;cursor:pointer}
.htbtn2{display:inline-block;background:transparent;color:var(--tx);border:1px solid var(--bd);padding:.85rem 2rem;font-family:var(--ff);font-size:.95rem;font-weight:800;letter-spacing:1px;text-transform:uppercase;border-radius:4px;cursor:pointer}
.stats{background:#13161F;border-top:1px solid var(--bd);border-bottom:1px solid var(--bd);padding:1.8rem 3rem;display:flex;justify-content:space-around;align-items:center;flex-wrap:wrap;gap:1.5rem}
.stat-n{font-family:var(--ff);font-size:2.5rem;font-weight:900;color:var(--or);line-height:1}
.stat-l{font-size:.7rem;color:var(--mt);text-transform:uppercase;letter-spacing:1.5px;margin-top:.25rem}
.sec{padding:5rem 3rem}
.sec-alt{background:var(--bg2)}
.stag{font-size:.68rem;font-weight:700;color:var(--or);text-transform:uppercase;letter-spacing:3px;margin-bottom:.7rem}
.stitle{font-family:var(--ff);font-size:clamp(1.8rem,3.5vw,2.8rem);font-weight:900;text-transform:uppercase;line-height:1.05;margin-bottom:.8rem;color:var(--tx)}
.stitle .or{color:var(--or)}
.ssub{font-size:.93rem;color:var(--mt);max-width:520px;line-height:1.75}
.svc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1.5px;background:var(--bd);border:1px solid var(--bd);border-radius:10px;overflow:hidden;margin-top:2.5rem}
.svc-card{background:#13161F;padding:2rem;position:relative;overflow:hidden;transition:background .25s}
.svc-card::before{content:'';position:absolute;top:0;left:0;width:3px;height:0;background:var(--or);transition:height .3s}
.svc-card:hover{background:#181C27}
.svc-card:hover::before{height:100%}
.svc-ic{font-size:2.2rem;margin-bottom:1rem;display:block}
.svc-nm{font-family:var(--ff);font-size:1.2rem;font-weight:800;text-transform:uppercase;color:var(--tx);margin-bottom:.5rem}
.svc-ds{font-size:.85rem;color:var(--mt);line-height:1.7}
.svc-tags{display:flex;flex-wrap:wrap;gap:.35rem;margin-top:1rem}
.svc-tag{font-size:.65rem;font-weight:700;color:var(--or);background:rgba(232,98,26,.08);border:1px solid rgba(232,98,26,.2);padding:.2rem .55rem;border-radius:3px;text-transform:uppercase}
.why-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1.5rem;margin-top:2.5rem}
.why-card{padding:1.8rem;border:1px solid var(--bd);border-radius:9px;background:#13161F;transition:border-color .25s,transform .2s}
.why-card:hover{border-color:var(--or);transform:translateY(-3px)}
.why-n{font-family:var(--ff);font-size:2.6rem;font-weight:900;color:rgba(232,98,26,.14);line-height:1;margin-bottom:.4rem}
.why-t{font-family:var(--ff);font-size:1.05rem;font-weight:800;text-transform:uppercase;color:var(--tx);margin-bottom:.4rem}
.why-d{font-size:.84rem;color:var(--mt);line-height:1.6}
.proc{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));margin-top:2.5rem}
.proc-step{padding:1.8rem 1.2rem;text-align:center;position:relative}
.proc-step::after{content:'→';position:absolute;right:-.3rem;top:2rem;font-size:1.3rem;color:var(--bd)}
.proc-step:last-child::after{display:none}
.proc-circle{width:56px;height:56px;background:#181C27;border:2px solid var(--bd);border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:var(--ff);font-size:1.3rem;font-weight:900;color:var(--or);margin:0 auto .9rem}
.proc-step:hover .proc-circle{border-color:var(--or)}
.proc-t{font-family:var(--ff);font-size:.95rem;font-weight:800;text-transform:uppercase;color:var(--tx);margin-bottom:.35rem}
.proc-d{font-size:.8rem;color:var(--mt);line-height:1.5}
.c-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1.2rem;margin-top:2.2rem}
.c-card{background:#13161F;border:1px solid var(--bd);border-radius:10px;padding:1.6rem;transition:border-color .25s}
.c-card:hover{border-color:var(--or)}
.c-ic{font-size:1.8rem;margin-bottom:.7rem}
.c-lbl{font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:1.5px;color:var(--mt);margin-bottom:.3rem}
.c-val{font-size:.9rem;color:var(--tx);line-height:1.55}
.footer{background:var(--bg);border-top:1px solid var(--bd);padding:2.5rem 3rem;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1.2rem}
.fl{font-family:var(--ff);font-size:1.3rem;font-weight:900;color:var(--tx)}
.fl em{color:var(--or);font-style:normal}
.fcopy{font-size:.78rem;color:var(--mt)}
.flinks{display:flex;gap:1.3rem}
.flink{font-size:.78rem;color:var(--mt)}
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea{background:#181C27!important;border:1px solid #1F2436!important;border-radius:6px!important;color:#E8EAF2!important;font-family:'Barlow',sans-serif!important}
[data-testid="stTextInput"] input:focus,[data-testid="stTextArea"] textarea:focus{border-color:#E8621A!important;box-shadow:0 0 0 2px rgba(232,98,26,.15)!important}
[data-testid="stSelectbox"]>div>div{background:#181C27!important;border:1px solid #1F2436!important;color:#E8EAF2!important;border-radius:6px!important}
[data-testid="baseButton-primary"]{background:#E8621A!important;border:none!important;border-radius:4px!important;font-family:'Barlow Condensed',sans-serif!important;font-weight:800!important;letter-spacing:1px!important;text-transform:uppercase!important;font-size:1rem!important}
[data-testid="baseButton-primary"]:hover{background:#c4510f!important}
[data-testid="baseButton-secondary"]{background:transparent!important;border:1px solid #1F2436!important;color:#5A6070!important;border-radius:4px!important}
[data-testid="baseButton-secondary"]:hover{border-color:#E8621A!important;color:#E8621A!important}
.stSuccess{background:rgba(34,197,94,.1)!important;border:1px solid rgba(34,197,94,.3)!important;border-radius:8px!important}
.stWarning{background:rgba(232,98,26,.1)!important;border:1px solid rgba(232,98,26,.3)!important;border-radius:8px!important}
@keyframes fadeUp{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
.fu1{animation:fadeUp .5s .1s both}.fu2{animation:fadeUp .5s .25s both}.fu3{animation:fadeUp .5s .4s both}.fu4{animation:fadeUp .5s .55s both}
</style>
""", unsafe_allow_html=True)

# NAVBAR
st.markdown("""
<nav class="nav">
  <div class="nav-logo">A<em>TO</em>Z &nbsp;<em>FORWARD</em></div>
  <div class="nav-links">
    <a class="nav-link" href="#services">Services</a>
    <a class="nav-link" href="#why-us">Why Us</a>
    <a class="nav-link" href="#process">Process</a>
    <a class="nav-link" href="#contact">Contact</a>
    <a class="nav-link nav-cta" href="#quote">Get Quote</a>
  </div>
</nav>
""", unsafe_allow_html=True)

# HERO
st.markdown("""
<section class="hero" id="home">
  <div class="hero-grid"></div><div class="hero-glow"></div><div class="hero-glow2"></div>
  <div class="hero-inner">
    <div class="badge fu1">🌐 &nbsp; Global Logistics Partner</div>
    <h1 class="hero-title fu2">MOVE<br><span class="or">ANYTHING</span><br><span class="sk">ANYWHERE</span></h1>
    <p class="hero-sub fu3">A to Z Forward — your end-to-end logistics partner for Air Freight, Sea Freight, Road Transport, Warehousing, and Customs Clearance. Trusted by businesses worldwide.</p>
    <div class="fu4">
      <a class="htbtn" href="#quote">Get a Free Quote</a>
      <a class="htbtn2" href="#services">Our Services</a>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

# STATS
st.markdown("""
<div class="stats">
  <div><div class="stat-n">500+</div><div class="stat-l">Clients Served</div></div>
  <div><div class="stat-n">50+</div><div class="stat-l">Countries Covered</div></div>
  <div><div class="stat-n">10K+</div><div class="stat-l">Shipments Handled</div></div>
  <div><div class="stat-n">15+</div><div class="stat-l">Years Experience</div></div>
  <div><div class="stat-n">99%</div><div class="stat-l">On-Time Delivery</div></div>
</div>
""", unsafe_allow_html=True)

# SERVICES
st.markdown("""
<section class="sec" id="services">
  <div class="stag">What We Do</div>
  <h2 class="stitle">End-to-End <span class="or">Logistics</span> Solutions</h2>
  <p class="ssub">From a single parcel to full container loads — every link in your supply chain handled with precision.</p>
  <div class="svc-grid">
    <div class="svc-card"><span class="svc-ic">✈️</span><div class="svc-nm">Air Freight</div><p class="svc-ds">Fast, reliable air cargo for time-sensitive shipments. Global coverage with guaranteed 1–5 day transit times.</p><div class="svc-tags"><span class="svc-tag">Express</span><span class="svc-tag">Charter</span><span class="svc-tag">Consolidation</span></div></div>
    <div class="svc-card"><span class="svc-ic">🚢</span><div class="svc-nm">Sea Freight</div><p class="svc-ds">Cost-effective ocean freight for large shipments. Full container (FCL) and less-than-container (LCL) options.</p><div class="svc-tags"><span class="svc-tag">FCL</span><span class="svc-tag">LCL</span><span class="svc-tag">RoRo</span></div></div>
    <div class="svc-card"><span class="svc-ic">🚛</span><div class="svc-nm">Road Transport</div><p class="svc-ds">Door-to-door road transport across domestic and cross-border routes. GPS-tracked fleet, 24/7 monitoring.</p><div class="svc-tags"><span class="svc-tag">FTL</span><span class="svc-tag">LTL</span><span class="svc-tag">Last Mile</span></div></div>
    <div class="svc-card"><span class="svc-ic">🏭</span><div class="svc-nm">Warehousing</div><p class="svc-ds">Secure modern warehousing with advanced inventory management. Short and long-term storage with 3PL services.</p><div class="svc-tags"><span class="svc-tag">Temp Ctrl</span><span class="svc-tag">Bonded</span><span class="svc-tag">3PL</span></div></div>
    <div class="svc-card"><span class="svc-ic">📋</span><div class="svc-nm">Customs Clearance</div><p class="svc-ds">Expert brokerage for smooth, compliant clearance at every port. All documentation handled by our team.</p><div class="svc-tags"><span class="svc-tag">Import</span><span class="svc-tag">Export</span><span class="svc-tag">Transit</span></div></div>
    <div class="svc-card"><span class="svc-ic">🔗</span><div class="svc-nm">Supply Chain</div><p class="svc-ds">End-to-end supply chain consulting and management. We optimize your logistics for efficiency and lower cost.</p><div class="svc-tags"><span class="svc-tag">Consulting</span><span class="svc-tag">Analytics</span><span class="svc-tag">Optimization</span></div></div>
  </div>
</section>
""", unsafe_allow_html=True)

# WHY US
st.markdown("""
<section class="sec sec-alt" id="why-us">
  <div class="stag">Why Choose Us</div>
  <h2 class="stitle">The <span class="or">A to Z Forward</span> Advantage</h2>
  <p class="ssub">We don't just move cargo — we deliver peace of mind. Here's what sets us apart.</p>
  <div class="why-grid">
    <div class="why-card"><div class="why-n">01</div><div class="why-t">Real-Time Tracking</div><p class="why-d">Live GPS tracking and milestone notifications at every stage of your shipment.</p></div>
    <div class="why-card"><div class="why-n">02</div><div class="why-t">Dedicated Account Manager</div><p class="why-d">A single point of contact available 24/7 for queries, changes, and emergencies.</p></div>
    <div class="why-card"><div class="why-n">03</div><div class="why-t">Competitive Pricing</div><p class="why-d">Transparent, all-inclusive pricing with zero hidden fees. Best rates guaranteed.</p></div>
    <div class="why-card"><div class="why-n">04</div><div class="why-t">Compliance Experts</div><p class="why-d">Our customs team ensures zero delays at borders across all international routes.</p></div>
    <div class="why-card"><div class="why-n">05</div><div class="why-t">15+ Years Expertise</div><p class="why-d">Handling diverse cargo across pharma, automotive, retail, and electronics.</p></div>
    <div class="why-card"><div class="why-n">06</div><div class="why-t">Global Network</div><p class="why-d">Top carrier partnerships in 50+ countries ensure reliable delivery anywhere.</p></div>
  </div>
</section>
""", unsafe_allow_html=True)

# PROCESS
st.markdown("""
<section class="sec" id="process">
  <div class="stag">How It Works</div>
  <h2 class="stitle">Simple. <span class="or">Streamlined.</span> Delivered.</h2>
  <p class="ssub">From inquiry to delivery — transparent and hassle-free every step of the way.</p>
  <div class="proc">
    <div class="proc-step"><div class="proc-circle">01</div><div class="proc-t">Get a Quote</div><p class="proc-d">Fill in details and get a competitive quote within hours.</p></div>
    <div class="proc-step"><div class="proc-circle">02</div><div class="proc-t">Book & Confirm</div><p class="proc-d">Confirm booking. We assign a manager and plan your route.</p></div>
    <div class="proc-step"><div class="proc-circle">03</div><div class="proc-t">Pickup & Pack</div><p class="proc-d">We collect, inspect, document and prepare your cargo.</p></div>
    <div class="proc-step"><div class="proc-circle">04</div><div class="proc-t">In Transit</div><p class="proc-d">Track in real-time. Issues handled proactively by our team.</p></div>
    <div class="proc-step"><div class="proc-circle">05</div><div class="proc-t">Delivered</div><p class="proc-d">Customs cleared and last-mile delivered with full docs.</p></div>
  </div>
</section>
""", unsafe_allow_html=True)

# QUOTE FORM
st.markdown("""
<section class="sec sec-alt" id="quote">
  <div style="text-align:center;margin-bottom:2.5rem">
    <div class="stag" style="text-align:center">Get Started</div>
    <h2 class="stitle">Request a <span class="or">Free Quote</span></h2>
    <p class="ssub" style="margin:0 auto">Tell us about your shipment and we'll respond within 2 hours.</p>
  </div>
</section>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div style="max-width:820px;margin:0 auto;padding:0 2rem 5rem">', unsafe_allow_html=True)
    st.markdown('<div style="background:#13161F;border:1px solid #1F2436;border-radius:14px;padding:2.5rem">', unsafe_allow_html=True)
    if st.session_state.quote_done:
        st.success("✅ Quote request submitted! Our team will contact you within 2 hours.")
        if st.button("Submit Another Request", type="secondary", key="qreset"):
            st.session_state.quote_done = False
            st.rerun()
    else:
        with st.form("quote_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                qname  = st.text_input("Full Name *", placeholder="John Smith")
                qcomp  = st.text_input("Company Name", placeholder="Your Company Ltd.")
                qorig  = st.text_input("Origin City / Port *", placeholder="Mumbai, India")
                qcargo = st.text_input("Cargo Type *", placeholder="Electronics, Machinery…")
                qwt    = st.text_input("Weight (kg) *", placeholder="500 kg")
            with c2:
                qemail = st.text_input("Email Address *", placeholder="john@company.com")
                qphone = st.text_input("Phone Number *", placeholder="+91 98765 43210")
                qdest  = st.text_input("Destination City / Port *", placeholder="Dubai, UAE")
                qsvc   = st.selectbox("Service Required *", ["Select Service","Air Freight","Sea Freight (FCL)","Sea Freight (LCL)","Road Transport","Warehousing","Customs Clearance","Full Supply Chain"])
                qdim   = st.text_input("Dimensions (L×W×H cm)", placeholder="100×80×60 cm")
            qnote = st.text_area("Special Requirements / Notes", placeholder="Hazardous material, temperature controlled, fragile…", height=90)
            if st.form_submit_button("Submit Quote Request →", type="primary", use_container_width=True):
                if qname and qemail and qorig and qdest and qcargo and qwt and qsvc != "Select Service":
                    st.session_state.quote_done = True
                    st.rerun()
                else:
                    st.warning("Please fill in all required fields (marked with *).")
    st.markdown('</div></div>', unsafe_allow_html=True)

# CONTACT
st.markdown("""
<section class="sec" id="contact">
  <div class="stag">Get in Touch</div>
  <h2 class="stitle">Contact <span class="or">Our Team</span></h2>
  <p class="ssub">Our logistics experts are ready to help with any question or custom solution.</p>
  <div class="c-cards">
    <div class="c-card"><div class="c-ic">📍</div><div class="c-lbl">Address</div><div class="c-val">A to Z Forward Logistics<br>New Delhi, India — 110001</div></div>
    <div class="c-card"><div class="c-ic">📞</div><div class="c-lbl">Phone</div><div class="c-val">+91 98765 43210<br>24/7 Emergency Line</div></div>
    <div class="c-card"><div class="c-ic">✉️</div><div class="c-lbl">Email</div><div class="c-val">info@atozforward.com<br>support@atozforward.com</div></div>
    <div class="c-card"><div class="c-ic">🕐</div><div class="c-lbl">Business Hours</div><div class="c-val">Mon–Sat: 9 AM – 7 PM<br>Emergency line always open</div></div>
  </div>
</section>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div style="max-width:700px;margin:0 auto;padding:0 2rem 5rem">', unsafe_allow_html=True)
    st.markdown('<div style="background:#13161F;border:1px solid #1F2436;border-radius:14px;padding:2.5rem">', unsafe_allow_html=True)
    st.markdown('<p style="font-family:\'Barlow Condensed\',sans-serif;font-weight:800;font-size:1.4rem;text-transform:uppercase;margin-bottom:1.5rem;color:#E8EAF2">Send Us a Message</p>', unsafe_allow_html=True)
    if st.session_state.contact_done:
        st.success("✅ Message received! We'll get back to you within 24 hours.")
        if st.button("Send Another Message", type="secondary", key="creset"):
            st.session_state.contact_done = False
            st.rerun()
    else:
        with st.form("contact_form", clear_on_submit=True):
            cc1, cc2 = st.columns(2)
            with cc1:
                cname  = st.text_input("Your Name *", placeholder="Jane Doe")
            with cc2:
                cemail = st.text_input("Email *", placeholder="jane@company.com")
            csub = st.selectbox("Subject", ["General Inquiry","Service Question","Quote Request","Shipment Issue","Partnership / Business","Other"])
            cmsg = st.text_area("Message *", placeholder="Tell us how we can help…", height=130)
            if st.form_submit_button("Send Message →", type="primary", use_container_width=True):
                if cname and cemail and cmsg:
                    st.session_state.contact_done = True
                    st.rerun()
                else:
                    st.warning("Please fill in your name, email, and message.")
    st.markdown('</div></div>', unsafe_allow_html=True)

# FOOTER
st.markdown("""
<footer class="footer">
  <div><div class="fl">A<em>TO</em>Z &nbsp;<em>FORWARD</em></div><div class="fcopy" style="margin-top:.3rem">Your global logistics partner — A to Z.</div></div>
  <div class="flinks">
    <a class="flink" href="#services">Services</a>
    <a class="flink" href="#why-us">Why Us</a>
    <a class="flink" href="#process">Process</a>
    <a class="flink" href="#quote">Quote</a>
    <a class="flink" href="#contact">Contact</a>
  </div>
  <div class="fcopy">© 2025 A to Z Forward. All rights reserved.</div>
</footer>
<div style="height:100px"></div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# CHATBOT — fixed bottom-right
# ══════════════════════════════════════════════
st.markdown("""
<style>
.chat-fab-fixed{position:fixed;bottom:1.8rem;right:1.8rem;z-index:9999;width:60px;height:60px;background:#E8621A;border-radius:50%;border:none;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 6px 28px rgba(232,98,26,.45);font-size:1.4rem;color:#fff;transition:transform .2s,box-shadow .2s}
.chat-fab-fixed:hover{transform:scale(1.08);box-shadow:0 10px 36px rgba(232,98,26,.55)}
.chat-window{position:fixed;bottom:5.2rem;right:1.8rem;z-index:9998;width:340px;background:#13161F;border:1px solid #1F2436;border-radius:14px;overflow:hidden;box-shadow:0 16px 48px rgba(0,0,0,.65);display:flex;flex-direction:column}
.chat-hd{background:#181C27;border-bottom:1px solid #1F2436;padding:.85rem 1.1rem;display:flex;align-items:center;gap:.75rem}
.chat-av{width:34px;height:34px;min-width:34px;background:#E8621A;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1rem}
.chat-nm{font-family:'Barlow Condensed',sans-serif;font-size:.95rem;font-weight:800;text-transform:uppercase;color:#E8EAF2}
.chat-st{font-size:.68rem;color:#4ade80}
.chat-msgs{padding:.9rem;display:flex;flex-direction:column;gap:.7rem;max-height:260px;overflow-y:auto}
.chat-msgs::-webkit-scrollbar{width:3px}
.chat-msgs::-webkit-scrollbar-thumb{background:#1F2436;border-radius:2px}
.msg-bot{max-width:86%;background:#181C27;border:1px solid #1F2436;border-radius:10px;border-bottom-left-radius:3px;padding:.65rem .9rem;font-size:.83rem;line-height:1.55;color:#E8EAF2;align-self:flex-start}
.msg-usr{max-width:86%;background:#E8621A;border-radius:10px;border-bottom-right-radius:3px;padding:.65rem .9rem;font-size:.83rem;line-height:1.55;color:#fff;align-self:flex-end;margin-left:auto}
.msg-t{font-size:.62rem;color:#5A6070;margin-top:.2rem}
.msg-usr .msg-t{text-align:right;color:rgba(255,255,255,.55)}
.qrs{padding:.3rem .9rem .6rem;display:flex;flex-wrap:wrap;gap:.35rem}
.qr-btn{font-size:.72rem;font-weight:600;color:#E8621A;background:rgba(232,98,26,.08);border:1px solid rgba(232,98,26,.25);border-radius:100px;padding:.25rem .7rem;cursor:pointer;white-space:nowrap;transition:background .2s}
.qr-btn:hover{background:rgba(232,98,26,.2)}
</style>
""", unsafe_allow_html=True)

# Build chat messages HTML
def build_msgs_html():
    html = '<div class="chat-msgs" id="cmsgs">'
    for m in st.session_state.messages[-10:]:
        t = datetime.datetime.now().strftime("%I:%M %p")
        content = m["content"].replace("\n", "<br>")
        cls = "msg-bot" if m["role"] == "assistant" else "msg-usr"
        html += f'<div class="{cls}">{content}<div class="msg-t">{t}</div></div>'
    html += '</div>'
    return html

# FAB toggle
_, fcol = st.columns([20, 1])
with fcol:
    fab_icon = "✕" if st.session_state.chat_open else "💬"
    if st.button(fab_icon, key="fab_toggle", help="Chat with ZAX"):
        st.session_state.chat_open = not st.session_state.chat_open
        st.rerun()

st.markdown("""
<style>
/* Style the FAB button as fixed circle */
div[data-testid="column"]:last-child > div > div > div > button {
    position:fixed!important;bottom:1.8rem!important;right:1.8rem!important;
    width:60px!important;height:60px!important;border-radius:50%!important;
    background:#E8621A!important;border:none!important;color:#fff!important;
    font-size:1.4rem!important;z-index:9999!important;
    box-shadow:0 6px 28px rgba(232,98,26,.45)!important;padding:0!important;
}
</style>
""", unsafe_allow_html=True)

if st.session_state.chat_open:
    # Chat window header
    st.markdown(f"""
    <div class="chat-window">
      <div class="chat-hd">
        <div class="chat-av">🤖</div>
        <div><div class="chat-nm">ZAX — AI Assistant</div><div class="chat-st">● Online — A to Z Forward</div></div>
      </div>
      {build_msgs_html()}
    </div>
    """, unsafe_allow_html=True)

    # Quick replies
    st.markdown('<div style="position:fixed;bottom:10.8rem;right:1.8rem;z-index:9998;width:340px;background:#13161F;border-left:1px solid #1F2436;border-right:1px solid #1F2436;padding:.3rem .9rem .6rem;display:flex;flex-wrap:wrap;gap:.35rem">', unsafe_allow_html=True)
    qcols = st.columns(3)
    quick = ["Track shipment", "Get a quote", "Document list"]
    for i, q in enumerate(quick):
        with qcols[i]:
            if st.button(q, key=f"qr_{i}", use_container_width=True):
                if not st.session_state.key_activated:
                    st.warning("Please enter your Groq API key first.")
                else:
                    st.session_state.messages.append({"role": "user", "content": q})
                    with st.spinner(""):
                        reply = get_ai_reply(st.session_state.messages, st.session_state.groq_key)
                    st.session_state.messages.append({"role": "assistant", "content": reply})
                    st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # API key input OR chat input
    st.markdown('<div style="position:fixed;bottom:1.8rem;right:1.8rem;z-index:9998;width:340px;background:#13161F;border:1px solid #1F2436;border-top:1px solid #1F2436;border-bottom-left-radius:14px;border-bottom-right-radius:14px;padding:.8rem">', unsafe_allow_html=True)

    if not st.session_state.key_activated:
        st.markdown('<div style="font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:#5A6070;margin-bottom:.5rem">🔑 Enter Groq API Key to activate ZAX</div>', unsafe_allow_html=True)
        key_val = st.text_input("apikey", placeholder="Paste your key here (gsk_...)", label_visibility="collapsed", type="password", key="key_input_field")
        if st.button("Activate Chatbot ✓", type="primary", use_container_width=True, key="activate_key"):
            if key_val and key_val.strip().startswith("gsk_"):
                st.session_state.groq_key = key_val.strip()
                st.session_state.key_activated = True
                st.rerun()
            else:
                st.warning("Key must start with gsk_ — get yours free at console.groq.com")
    else:
        ic, sc = st.columns([5, 1])
        with ic:
            user_input = st.text_input("chatmsg", placeholder="Ask ZAX anything…", label_visibility="collapsed", key="chat_input_main")
        with sc:
            send = st.button("➤", type="primary", key="send_chat")

        if (send or user_input) and user_input.strip():
            st.session_state.messages.append({"role": "user", "content": user_input.strip()})
            with st.spinner(""):
                reply = get_ai_reply(st.session_state.messages, st.session_state.groq_key)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            st.rerun()

        rc1, rc2 = st.columns(2)
        with rc1:
            if st.button("🗑 Clear", type="secondary", use_container_width=True, key="clear_chat"):
                st.session_state.messages = [{"role": "assistant", "content": "👋 Hi! I'm ZAX. How can I help you today?"}]
                st.rerun()
        with rc2:
            if st.button("🔑 Change Key", type="secondary", use_container_width=True, key="change_key"):
                st.session_state.groq_key = ""
                st.session_state.key_activated = False
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
