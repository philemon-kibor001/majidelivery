import streamlit as st
import json
import os
from datetime import datetime

# ─── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="💧 MajiDelivery Eldoret",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;}
.stApp{background:#0D1117;color:#E6EDF3;}
[data-testid="stSidebar"]{background:#0D1117;border-right:1px solid #30363D;}
[data-testid="stSidebar"] *{color:#E6EDF3 !important;}
[data-testid="metric-container"]{background:#161B22;border:1px solid #30363D;border-radius:12px;padding:1rem;}
.stButton>button{background:#0A84FF;color:white;border:none;border-radius:8px;
  font-family:'Syne',sans-serif;font-weight:700;padding:0.6rem 1.5rem;transition:all 0.2s;width:100%;}
.stButton>button:hover{background:#0070D8;transform:translateY(-1px);}
.stTextInput>div>div>input,.stSelectbox>div>div,.stNumberInput>div>div>input,
.stTextArea>div>div>textarea{background:#161B22 !important;border:1px solid #30363D !important;
  color:#E6EDF3 !important;border-radius:8px !important;}
.mcard{background:#161B22;border:1px solid #30363D;border-radius:12px;padding:1.4rem;margin-bottom:1rem;transition:border-color 0.2s;}
.mcard:hover{border-color:#0A84FF;}
.htitle{font-family:'Syne',sans-serif;font-size:2.6rem;font-weight:800;color:#E6EDF3;line-height:1.1;}
.hblue{color:#0A84FF;}
.stitle{font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:700;color:#E6EDF3;margin-bottom:.2rem;}
.bp{background:rgba(227,179,65,.15);color:#E3B341;padding:.2rem .75rem;border-radius:20px;font-size:.8rem;font-weight:600;}
.bd{background:rgba(63,185,80,.15);color:#3FB950;padding:.2rem .75rem;border-radius:20px;font-size:.8rem;font-weight:600;}
.bt{background:rgba(10,132,255,.15);color:#0A84FF;padding:.2rem .75rem;border-radius:20px;font-size:.8rem;font-weight:600;}
.bc{background:rgba(247,129,102,.15);color:#F78166;padding:.2rem .75rem;border-radius:20px;font-size:.8rem;font-weight:600;}
.sbox{background:rgba(63,185,80,.08);border:1px solid rgba(63,185,80,.25);border-radius:12px;padding:1.5rem;text-align:center;}
.ibox{background:rgba(10,132,255,.08);border:1px solid rgba(10,132,255,.2);border-radius:10px;padding:1rem;margin:.75rem 0;font-size:.9rem;color:#8B949E;}
</style>
""", unsafe_allow_html=True)

# ─── Storage files ─────────────────────────────────────────────────────────────
ORDERS_FILE    = "maji_orders.json"
SUPPLIERS_FILE = "maji_suppliers.json"

# ─── Default 20 suppliers ──────────────────────────────────────────────────────
DEFAULT_SUPPLIERS = [
    {"id":1,  "name":"Mama Wanjiru Water",     "area":"Huruma",       "phone":"0712 345 678","price_20l":50,"rating":4.8,"lat":-0.0300,"lng":35.2700,"available":True},
    {"id":2,  "name":"Kiprotich Supplies",      "area":"Langas",       "phone":"0723 456 789","price_20l":45,"rating":4.6,"lat":-0.0450,"lng":35.2600,"available":True},
    {"id":3,  "name":"Pioneer Water Co.",       "area":"Pioneer",      "phone":"0734 567 890","price_20l":55,"rating":4.9,"lat":-0.0200,"lng":35.2800,"available":True},
    {"id":4,  "name":"Munyaka Fresh Water",     "area":"Munyaka",      "phone":"0745 678 901","price_20l":50,"rating":4.7,"lat":-0.0350,"lng":35.2550,"available":True},
    {"id":5,  "name":"Kapsoya Springs",         "area":"Kapsoya",      "phone":"0756 789 012","price_20l":48,"rating":4.5,"lat":-0.0500,"lng":35.3000,"available":True},
    {"id":6,  "name":"Eldoret CBD Water",       "area":"CBD",          "phone":"0767 890 123","price_20l":60,"rating":4.7,"lat":-0.0200,"lng":35.2698,"available":True},
    {"id":7,  "name":"Sosiani River Supplies",  "area":"Sosiani",      "phone":"0778 901 234","price_20l":47,"rating":4.4,"lat":-0.0600,"lng":35.2900,"available":True},
    {"id":8,  "name":"Elgon View Deliveries",   "area":"Elgon View",   "phone":"0789 012 345","price_20l":55,"rating":4.8,"lat":-0.0100,"lng":35.2750,"available":True},
    {"id":9,  "name":"Annex Fresh Water",       "area":"Annex",        "phone":"0790 123 456","price_20l":50,"rating":4.6,"lat":-0.0250,"lng":35.2650,"available":True},
    {"id":10, "name":"West Indies Water Co.",   "area":"West Indies",  "phone":"0701 234 567","price_20l":52,"rating":4.5,"lat":-0.0400,"lng":35.2500,"available":True},
    {"id":11, "name":"Rupa Mall Water Point",   "area":"Rupa",         "phone":"0712 345 999","price_20l":58,"rating":4.7,"lat":-0.0180,"lng":35.2710,"available":True},
    {"id":12, "name":"Kimumu Springs",          "area":"Kimumu",       "phone":"0723 456 888","price_20l":46,"rating":4.5,"lat":-0.0700,"lng":35.3100,"available":True},
    {"id":13, "name":"Huruma Hills Water",      "area":"Huruma Hills", "phone":"0734 567 777","price_20l":50,"rating":4.6,"lat":-0.0320,"lng":35.2720,"available":True},
    {"id":14, "name":"Racecourse Supplies",     "area":"Racecourse",   "phone":"0745 678 666","price_20l":53,"rating":4.4,"lat":-0.0150,"lng":35.2780,"available":True},
    {"id":15, "name":"Kamukunji Water Depot",   "area":"Kamukunji",    "phone":"0756 789 555","price_20l":48,"rating":4.6,"lat":-0.0280,"lng":35.2680,"available":True},
    {"id":16, "name":"Uganda Road Water",       "area":"Uganda Road",  "phone":"0767 890 444","price_20l":55,"rating":4.8,"lat":-0.0220,"lng":35.2620,"available":True},
    {"id":17, "name":"Chepkoilel Fresh",        "area":"Chepkoilel",   "phone":"0778 901 333","price_20l":44,"rating":4.3,"lat":-0.0800,"lng":35.3200,"available":True},
    {"id":18, "name":"Bondeni Clean Water",     "area":"Bondeni",      "phone":"0789 012 222","price_20l":49,"rating":4.5,"lat":-0.0380,"lng":35.2580,"available":True},
    {"id":19, "name":"Moi University Water",    "area":"Moi University","phone":"0790 123 111","price_20l":42,"rating":4.7,"lat":-0.0900,"lng":35.3300,"available":True},
    {"id":20, "name":"Elgon Road Supplies",     "area":"Elgon Road",   "phone":"0701 234 000","price_20l":51,"rating":4.6,"lat":-0.0130,"lng":35.2760,"available":True},
]

SIZES    = {"20 Litres (Jerry can)":20,"50 Litres (Drum)":50,"100 Litres (Large drum)":100}
TIMES    = ["Morning (7AM – 12PM)","Afternoon (12PM – 5PM)","Evening (5PM – 8PM)","As Soon As Possible"]
STATUSES = ["Pending","In Transit","Delivered","Cancelled"]

# ─── Data helpers ──────────────────────────────────────────────────────────────
def load_json(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default

def save_json(path, data):
    with open(path,"w") as f:
        json.dump(data, f, indent=2)

def load_suppliers():
    return load_json(SUPPLIERS_FILE, DEFAULT_SUPPLIERS)

def save_suppliers(s):
    save_json(SUPPLIERS_FILE, s)

def load_orders():
    return load_json(ORDERS_FILE, [])

def save_orders(o):
    save_json(ORDERS_FILE, o)

def get_supplier(area, suppliers):
    return next((s for s in suppliers if s["area"]==area), suppliers[0])

def status_badge(status):
    cls = {"Pending":"bp","Delivered":"bd","In Transit":"bt","Cancelled":"bc"}.get(status,"bp")
    return f'<span class="{cls}">{status}</span>'

def next_supplier_id(suppliers):
    return max((s["id"] for s in suppliers), default=0) + 1

# ─── Map HTML ──────────────────────────────────────────────────────────────────
def build_map_html(suppliers, selected_area=None):
    markers_js = ""
    for s in suppliers:
        color = "#0A84FF" if s.get("available", True) else "#F78166"
        pulse = "true" if selected_area and s["area"] == selected_area else "false"
        popup = f"""<b>{s['name']}</b><br>📍 {s['area']}<br>📱 {s['phone']}<br>
                    💧 KES {s['price_20l']}/20L<br>⭐ {s['rating']}"""
        markers_js += f"""
        (function(){{
          var circle = L.circleMarker([{s['lat']},{s['lng']}], {{
            radius: {14 if pulse=='true' else 9},
            fillColor: "{color}",
            color: "{'#ffffff' if pulse=='true' else color}",
            weight: {3 if pulse=='true' else 1},
            opacity: 1,
            fillOpacity: 0.9
          }}).addTo(map);
          circle.bindPopup(`{popup}`);
          {"circle.openPopup();" if pulse=='true' else ""}
        }})();
        """

    return f"""
<!DOCTYPE html><html><head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  body{{margin:0;padding:0;background:#0D1117;}}
  #map{{width:100%;height:480px;border-radius:12px;}}
  .leaflet-popup-content-wrapper{{background:#161B22;color:#E6EDF3;border:1px solid #30363D;border-radius:10px;}}
  .leaflet-popup-tip{{background:#161B22;}}
  .leaflet-tile{{filter:brightness(0.7) saturate(1.2) hue-rotate(180deg) invert(1);}}
</style>
</head><body>
<div id="map"></div>
<script>
  var map = L.map('map',{{zoomControl:true,scrollWheelZoom:false}}).setView([-0.0300, 35.2698], 13);
  L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{
    attribution:'© OpenStreetMap',maxZoom:18
  }}).addTo(map);

  // Eldoret city center marker
  L.circleMarker([-0.0200, 35.2698],{{
    radius:6,fillColor:'#E3B341',color:'#fff',weight:2,fillOpacity:1
  }}).addTo(map).bindPopup('<b>🏙️ Eldoret CBD</b>');

  {markers_js}
</script>
</body></html>"""

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💧 MajiDelivery")
    st.markdown("<small style='color:#8B949E'>Eldoret, Kenya 🇰🇪</small>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("Navigate",[
        "🏠 Home","🚰 Order Water","📦 Track Order",
        "🗺️ Map & Suppliers","⚙️ Admin"
    ], label_visibility="collapsed")
    st.markdown("---")
    suppliers = load_suppliers()
    avail = len([s for s in suppliers if s.get("available",True)])
    st.markdown(f"<small style='color:#8B949E'>✅ {avail} suppliers online<br>📍 20 Eldoret areas covered</small>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    suppliers = load_suppliers()
    orders    = load_orders()

    st.markdown("""
    <div class='htitle'>Clean Water <span class='hblue'>Delivered</span><br>to Your Door 💧</div>
    <p style='color:#8B949E;font-size:1.1rem;margin:1rem 0 2rem;'>
    Order fresh water from 20 trusted local suppliers in Eldoret.<br>
    Pay via M-Pesa. Fast &amp; reliable.
    </p>""", unsafe_allow_html=True)

    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("Suppliers", len(suppliers), "verified")
    c2.metric("Areas Covered","20","estates")
    c3.metric("Starting Price","KES 42","per 20L")
    c4.metric("Delivery","< 2hrs","avg")
    c5.metric("Total Orders", len(orders),"placed")

    st.markdown("<br>", unsafe_allow_html=True)

    # Map preview on homepage
    st.markdown("<div class='stitle'>📍 Live Supplier Map</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1rem;'>Blue dots = active suppliers across Eldoret</p>", unsafe_allow_html=True)
    st.components.v1.html(build_map_html(suppliers), height=480)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='stitle'>How It Works</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Order in 3 simple steps</p>", unsafe_allow_html=True)

    s1,s2,s3,s4 = st.columns(4)
    for col,(icon,num,title,desc) in zip([s1,s2,s3,s4],[
        ("📱","01","Place Order","Choose area, quantity & delivery time in under 2 min."),
        ("🚚","02","Supplier Dispatches","Nearest verified supplier receives & prepares order."),
        ("💧","03","Delivered & Pay","Water arrives at door. Pay via M-Pesa on delivery."),
        ("⭐","04","Rate Experience","Help us maintain quality by rating your delivery."),
    ]):
        with col:
            st.markdown(f"""<div class='mcard'>
            <div style='font-family:Syne,sans-serif;font-size:2rem;font-weight:800;color:rgba(10,132,255,.2);'>{num}</div>
            <div style='font-size:1.8rem;margin:.4rem 0;'>{icon}</div>
            <div style='font-family:Syne,sans-serif;font-weight:700;margin-bottom:.4rem;'>{title}</div>
            <div style='color:#8B949E;font-size:.88rem;line-height:1.6;'>{desc}</div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ORDER WATER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🚰 Order Water":
    suppliers = load_suppliers()
    avail_suppliers = [s for s in suppliers if s.get("available",True)]
    areas = [s["area"] for s in avail_suppliers]

    st.markdown("<div class='stitle'>🚰 Order Water</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Fresh water delivered to your Eldoret home or office</p>", unsafe_allow_html=True)

    col_form, col_sum = st.columns([3,2])

    with col_form:
        with st.container():
            st.markdown("<div class='mcard'>", unsafe_allow_html=True)
            name      = st.text_input("👤 Full Name", placeholder="e.g. John Kipchoge")
            phone     = st.text_input("📱 Phone Number (M-Pesa)", placeholder="e.g. 0712345678")
            area      = st.selectbox("📍 Your Area / Estate", areas)
            size_lbl  = st.selectbox("🪣 Container Size", list(SIZES.keys()))
            qty       = st.number_input("🔢 Number of Containers", min_value=1, max_value=20, value=1)
            time_slot = st.selectbox("🕐 Preferred Delivery Time", TIMES)
            st.markdown("</div>", unsafe_allow_html=True)

    litres   = SIZES[size_lbl]
    supplier = get_supplier(area, avail_suppliers)
    total    = int(qty * (litres / 20) * supplier["price_20l"])

    with col_sum:
        st.markdown(f"""<div class='mcard'>
        <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.1rem;margin-bottom:1.2rem;'>📋 Order Summary</div>
        <div style='display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;color:#8B949E;'>
            <span>Supplier</span><span style='color:#E6EDF3;font-weight:500;'>{supplier["name"]}</span></div>
        <div style='display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;color:#8B949E;'>
            <span>Size</span><span style='color:#E6EDF3;'>{litres}L</span></div>
        <div style='display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;color:#8B949E;'>
            <span>Quantity</span><span style='color:#E6EDF3;'>{qty} container{"s" if qty>1 else ""}</span></div>
        <div style='display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;color:#8B949E;'>
            <span>Price/20L</span><span style='color:#E6EDF3;'>KES {supplier["price_20l"]}</span></div>
        <div style='display:flex;justify-content:space-between;margin-bottom:.6rem;font-size:.9rem;color:#8B949E;'>
            <span>Delivery</span><span style='color:#E6EDF3;'>{time_slot.split("(")[0].strip()}</span></div>
        <hr style='border-color:#30363D;margin:.75rem 0;'>
        <div style='display:flex;justify-content:space-between;font-size:1.1rem;font-weight:700;'>
            <span>Total</span><span style='color:#3FB950;'>KES {total}</span></div>
        <div style='margin-top:1rem;background:rgba(63,185,80,.08);border:1px solid rgba(63,185,80,.2);
                    border-radius:8px;padding:.75rem;text-align:center;font-size:.85rem;color:#3FB950;'>
            📱 Pay via M-Pesa on delivery</div>
        <div style='margin-top:.75rem;font-size:.8rem;color:#8B949E;'>
            📞 Supplier: <strong style='color:#E6EDF3;'>{supplier["phone"]}</strong><br>
            ⭐ Rating: {supplier["rating"]}</div>
        </div>""", unsafe_allow_html=True)

        # Mini map showing selected supplier
        st.markdown("<div style='margin-top:1rem;border-radius:10px;overflow:hidden;'>", unsafe_allow_html=True)
        st.components.v1.html(build_map_html([supplier], selected_area=area), height=220)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("✅ Place Order"):
        if not name.strip():
            st.error("Please enter your name.")
        elif not phone.strip() or len(phone.replace(" ","")) < 10:
            st.error("Please enter a valid phone number.")
        else:
            orders = load_orders()
            new_order = {
                "id": len(orders)+1,
                "customer_name": name.strip(),
                "phone": phone.strip(),
                "area": area,
                "litres": litres,
                "quantity": int(qty),
                "delivery_time": time_slot,
                "supplier": supplier,
                "total": total,
                "status": "Pending",
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            orders.append(new_order)
            save_orders(orders)
            st.markdown(f"""<div class='sbox'>
            <div style='font-size:3rem;'>✅</div>
            <div style='font-family:Syne,sans-serif;font-size:1.8rem;font-weight:800;margin:.5rem 0;'>Order Confirmed!</div>
            <p style='color:#8B949E;'>Hi <strong style='color:#E6EDF3;'>{name}</strong>, your water is on its way!</p>
            <p style='color:#3FB950;font-size:1.2rem;font-weight:700;'>Order #{new_order["id"]} · KES {total}</p>
            <p style='color:#8B949E;font-size:.9rem;'>
                Supplier: <strong style='color:#E6EDF3;'>{supplier["name"]}</strong> · {supplier["phone"]}</p>
            </div>""", unsafe_allow_html=True)
            st.balloons()

# ══════════════════════════════════════════════════════════════════════════════
# TRACK ORDER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📦 Track Order":
    st.markdown("<div class='stitle'>📦 Track Your Order</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Enter your phone number to see your orders</p>", unsafe_allow_html=True)

    phone_search = st.text_input("📱 Your M-Pesa Number", placeholder="e.g. 0712345678")

    if phone_search:
        orders = load_orders()
        my_orders = [o for o in orders if phone_search.strip() in o["phone"]]
        if my_orders:
            st.success(f"Found {len(my_orders)} order(s)")
            for o in reversed(my_orders):
                st.markdown(f"""<div class='mcard'>
                <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.05rem;margin-bottom:.5rem;'>
                    Order #{o["id"]} — {o["quantity"]}× {o["litres"]}L &nbsp; {status_badge(o["status"])}</div>
                <div style='color:#8B949E;font-size:.88rem;margin-bottom:.25rem;'>
                    📍 {o["area"]} &nbsp;·&nbsp; 🚚 {o["supplier"]["name"]}</div>
                <div style='color:#8B949E;font-size:.88rem;margin-bottom:.25rem;'>
                    🕐 {o["delivery_time"]} &nbsp;·&nbsp; 📅 {o["timestamp"]}</div>
                <div style='color:#3FB950;font-weight:700;margin-top:.5rem;'>Total: KES {o["total"]}</div>
                </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""<div class='mcard' style='text-align:center;padding:3rem;'>
            <div style='font-size:3rem;margin-bottom:1rem;'>🔍</div>
            <p style='color:#8B949E;'>No orders found for <strong style='color:#E6EDF3;'>{phone_search}</strong></p>
            </div>""", unsafe_allow_html=True)
    else:
        st.markdown("<div class='ibox'>💡 Enter the phone number you used when placing your order.</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MAP & SUPPLIERS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🗺️ Map & Suppliers":
    suppliers = load_suppliers()
    st.markdown("<div class='stitle'>🗺️ Eldoret Supplier Map</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1rem;'>All 20 verified water suppliers across Eldoret — click a dot for details</p>", unsafe_allow_html=True)

    # Filter
    col_f1, col_f2 = st.columns([2,1])
    with col_f1:
        search_area = st.text_input("🔍 Search by area or name", placeholder="e.g. Huruma, Pioneer...")
    with col_f2:
        show_avail = st.selectbox("Filter", ["All Suppliers","Available Only","Unavailable Only"])

    filtered = suppliers
    if search_area:
        filtered = [s for s in filtered if search_area.lower() in s["area"].lower() or search_area.lower() in s["name"].lower()]
    if show_avail == "Available Only":
        filtered = [s for s in filtered if s.get("available",True)]
    elif show_avail == "Unavailable Only":
        filtered = [s for s in filtered if not s.get("available",True)]

    # Full map
    st.components.v1.html(build_map_html(filtered), height=500)

    st.markdown(f"<br><div class='stitle' style='font-size:1.1rem;'>Showing {len(filtered)} suppliers</div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Supplier cards grid
    cols = st.columns(2)
    for i, s in enumerate(filtered):
        with cols[i % 2]:
            avail_badge = '<span class="bd">Available</span>' if s.get("available",True) else '<span class="bc">Unavailable</span>'
            stars = "⭐" * int(s["rating"])
            st.markdown(f"""<div class='mcard'>
            <div style='display:flex;justify-content:space-between;align-items:flex-start;'>
                <div style='font-size:2rem;'>💧</div>{avail_badge}</div>
            <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.1rem;margin:.5rem 0 .3rem;'>{s["name"]}</div>
            <div style='color:#8B949E;font-size:.88rem;margin-bottom:.75rem;'>📍 {s["area"]}, Eldoret</div>
            <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:.6rem;'>
                <div>
                    <div style='font-size:.75rem;color:#8B949E;text-transform:uppercase;letter-spacing:.05em;'>Price per 20L</div>
                    <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.4rem;color:#0A84FF;'>KES {s["price_20l"]}</div>
                </div>
                <div style='text-align:right;'>
                    <div style='font-size:.75rem;color:#8B949E;'>Rating</div>
                    <div style='font-weight:600;'>{s["rating"]} {stars}</div>
                </div>
            </div>
            <div style='color:#8B949E;font-size:.85rem;'>📱 {s["phone"]}</div>
            </div>""", unsafe_allow_html=True)

    # Register CTA
    st.markdown("""<div style='background:rgba(10,132,255,.06);border:1px solid rgba(10,132,255,.15);
    border-radius:12px;padding:2rem;text-align:center;margin-top:2rem;'>
    <div style='font-family:Syne,sans-serif;font-size:1.2rem;font-weight:700;margin-bottom:.5rem;'>
        Are you a water supplier in Eldoret?</div>
    <p style='color:#8B949E;'>Contact admin to join our platform and reach more customers.</p>
    <p style='color:#0A84FF;font-weight:600;'>📧 suppliers@majidelivery.co.ke</p>
    </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ADMIN
# ══════════════════════════════════════════════════════════════════════════════
elif page == "⚙️ Admin":
    st.markdown("<div class='stitle'>⚙️ Admin Dashboard</div>", unsafe_allow_html=True)

    # Admin tabs
    tab1, tab2, tab3 = st.tabs(["📦 Orders", "🚚 Manage Suppliers", "➕ Add Supplier"])

    # ── TAB 1: ORDERS ──────────────────────────────────────────────────────────
    with tab1:
        orders    = load_orders()
        suppliers = load_suppliers()

        total_o  = len(orders)
        pending  = len([o for o in orders if o["status"]=="Pending"])
        transit  = len([o for o in orders if o["status"]=="In Transit"])
        delivered= len([o for o in orders if o["status"]=="Delivered"])
        revenue  = int(sum(o.get("total",0)*0.10 for o in orders))

        c1,c2,c3,c4,c5 = st.columns(5)
        c1.metric("📦 Total",    total_o)
        c2.metric("⏳ Pending",  pending)
        c3.metric("🚚 Transit",  transit)
        c4.metric("✅ Delivered",delivered)
        c5.metric("💰 Commission",f"KES {revenue}")

        st.markdown("<br>", unsafe_allow_html=True)

        if orders:
            # Filter orders
            filter_status = st.selectbox("Filter by status", ["All"]+STATUSES)
            shown = orders if filter_status=="All" else [o for o in orders if o["status"]==filter_status]

            for o in reversed(shown):
                with st.expander(f"#{o['id']} — {o['customer_name']} | {o['area']} | KES {o['total']} | {o['status']}"):
                    col_d, col_a = st.columns([3,1])
                    with col_d:
                        st.markdown(f"""<div style='font-size:.9rem;line-height:2;'>
                        <b>Customer:</b> {o["customer_name"]}<br>
                        <b>Phone:</b> {o["phone"]}<br>
                        <b>Area:</b> {o["area"]}<br>
                        <b>Order:</b> {o["quantity"]}× {o["litres"]}L<br>
                        <b>Delivery:</b> {o["delivery_time"]}<br>
                        <b>Supplier:</b> {o["supplier"]["name"]} · {o["supplier"]["phone"]}<br>
                        <b>Total:</b> <span style='color:#3FB950;font-weight:700;'>KES {o["total"]}</span><br>
                        <b>Placed:</b> {o["timestamp"]}<br>
                        <b>Status:</b> {status_badge(o["status"])}
                        </div>""", unsafe_allow_html=True)
                    with col_a:
                        new_status = st.selectbox("Update",STATUSES,
                            index=STATUSES.index(o["status"]), key=f"st_{o['id']}")
                        if st.button("💾 Save",key=f"sv_{o['id']}"):
                            for order in orders:
                                if order["id"]==o["id"]:
                                    order["status"]=new_status
                            save_orders(orders)
                            st.success(f"Updated to {new_status}!")
                            st.rerun()
        else:
            st.markdown("""<div class='mcard' style='text-align:center;padding:3rem;'>
            <div style='font-size:3rem;'>📭</div>
            <p style='color:#8B949E;margin-top:1rem;'>No orders yet.</p>
            </div>""", unsafe_allow_html=True)

        st.markdown("<br>")
        with st.expander("🗑️ Danger Zone"):
            if st.button("⚠️ Clear All Orders"):
                save_orders([])
                st.success("All orders cleared!")
                st.rerun()

    # ── TAB 2: MANAGE SUPPLIERS ────────────────────────────────────────────────
    with tab2:
        suppliers = load_suppliers()
        st.markdown(f"**{len(suppliers)} suppliers registered**")
        st.markdown("<br>", unsafe_allow_html=True)

        for s in suppliers:
            with st.expander(f"{'✅' if s.get('available',True) else '❌'} #{s['id']} — {s['name']} | {s['area']} | KES {s['price_20l']}/20L"):
                col_e1, col_e2, col_e3 = st.columns([2,2,1])

                with col_e1:
                    new_name  = st.text_input("Name",  value=s["name"],  key=f"n_{s['id']}")
                    new_phone = st.text_input("Phone", value=s["phone"], key=f"p_{s['id']}")
                    new_area  = st.text_input("Area",  value=s["area"],  key=f"a_{s['id']}")

                with col_e2:
                    new_price  = st.number_input("Price/20L (KES)", value=s["price_20l"], min_value=20, max_value=200, key=f"pr_{s['id']}")
                    new_rating = st.number_input("Rating", value=float(s["rating"]), min_value=1.0, max_value=5.0, step=0.1, key=f"rt_{s['id']}")
                    new_avail  = st.checkbox("Available", value=s.get("available",True), key=f"av_{s['id']}")

                with col_e3:
                    new_lat = st.number_input("Latitude",  value=float(s["lat"]), format="%.4f", key=f"lat_{s['id']}")
                    new_lng = st.number_input("Longitude", value=float(s["lng"]), format="%.4f", key=f"lng_{s['id']}")

                col_save, col_del = st.columns(2)
                with col_save:
                    if st.button("💾 Update", key=f"upd_{s['id']}"):
                        for sup in suppliers:
                            if sup["id"] == s["id"]:
                                sup.update({
                                    "name":new_name,"phone":new_phone,"area":new_area,
                                    "price_20l":new_price,"rating":round(new_rating,1),
                                    "available":new_avail,"lat":new_lat,"lng":new_lng
                                })
                        save_suppliers(suppliers)
                        st.success("Supplier updated!")
                        st.rerun()
                with col_del:
                    if st.button("🗑️ Delete", key=f"del_{s['id']}"):
                        suppliers = [sup for sup in suppliers if sup["id"] != s["id"]]
                        save_suppliers(suppliers)
                        st.success(f"Deleted {s['name']}")
                        st.rerun()

    # ── TAB 3: ADD SUPPLIER ────────────────────────────────────────────────────
    with tab3:
        suppliers = load_suppliers()
        st.markdown("### ➕ Register New Supplier")
        st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Add a new water supplier to the MajiDelivery platform</p>", unsafe_allow_html=True)

        with st.form("add_supplier_form"):
            col_a1, col_a2 = st.columns(2)
            with col_a1:
                new_name   = st.text_input("Supplier Name *", placeholder="e.g. Nakuru Water Co.")
                new_area   = st.text_input("Area / Estate *",  placeholder="e.g. Nakuru Road")
                new_phone  = st.text_input("Phone Number *",   placeholder="e.g. 0712 345 678")
                new_price  = st.number_input("Price per 20L (KES) *", min_value=20, max_value=200, value=50)
            with col_a2:
                new_rating = st.number_input("Initial Rating", min_value=1.0, max_value=5.0, value=4.5, step=0.1)
                new_avail  = st.checkbox("Available immediately", value=True)
                new_lat    = st.number_input("Latitude (Eldoret ~-0.03)", value=-0.0300, format="%.4f",
                                             help="Find on Google Maps: right-click → copy coordinates")
                new_lng    = st.number_input("Longitude (Eldoret ~35.27)", value=35.2700, format="%.4f")

            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("➕ Add Supplier")

            if submitted:
                if not new_name.strip() or not new_area.strip() or not new_phone.strip():
                    st.error("Please fill in all required fields (Name, Area, Phone).")
                elif any(s["area"].lower() == new_area.strip().lower() for s in suppliers):
                    st.warning(f"A supplier for '{new_area}' already exists. Edit them in the Manage Suppliers tab.")
                else:
                    new_supplier = {
                        "id":        next_supplier_id(suppliers),
                        "name":      new_name.strip(),
                        "area":      new_area.strip(),
                        "phone":     new_phone.strip(),
                        "price_20l": int(new_price),
                        "rating":    round(new_rating, 1),
                        "available": new_avail,
                        "lat":       round(new_lat, 4),
                        "lng":       round(new_lng, 4),
                    }
                    suppliers.append(new_supplier)
                    save_suppliers(suppliers)
                    st.success(f"✅ {new_name} added successfully! They now appear on the map and in orders.")
                    st.balloons()
                    st.rerun()

        # Show current count
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"""<div class='ibox'>
        📊 Currently <strong style='color:#E6EDF3;'>{len(suppliers)}</strong> suppliers registered on the platform.
        New suppliers appear instantly on the map and in the order dropdown.
        </div>""", unsafe_allow_html=True)

        # Preview mini map of all suppliers
        st.markdown("**📍 Current supplier locations on map:**")
        st.components.v1.html(build_map_html(suppliers), height=350)
