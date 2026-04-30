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

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0D1117;
    border-right: 1px solid #30363D;
}
[data-testid="stSidebar"] * { color: #E6EDF3 !important; }

/* Main bg */
.stApp { background: #0D1117; color: #E6EDF3; }

/* Metric cards */
[data-testid="metric-container"] {
    background: #161B22;
    border: 1px solid #30363D;
    border-radius: 12px;
    padding: 1rem;
}

/* Buttons */
.stButton > button {
    background: #0A84FF;
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    padding: 0.6rem 1.5rem;
    transition: all 0.2s;
    width: 100%;
}
.stButton > button:hover { background: #0070D8; transform: translateY(-1px); }

/* Inputs */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stNumberInput > div > div > input {
    background: #161B22 !important;
    border: 1px solid #30363D !important;
    color: #E6EDF3 !important;
    border-radius: 8px !important;
}

/* Cards */
.maji-card {
    background: #161B22;
    border: 1px solid #30363D;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

.maji-card:hover { border-color: #0A84FF; }

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    color: #E6EDF3;
    line-height: 1.1;
    margin-bottom: 0.5rem;
}

.hero-blue { color: #0A84FF; }

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #E6EDF3;
    margin-bottom: 0.25rem;
}

.badge-pending {
    background: rgba(227,179,65,0.15);
    color: #E3B341;
    padding: 0.2rem 0.75rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}

.badge-delivered {
    background: rgba(63,185,80,0.15);
    color: #3FB950;
    padding: 0.2rem 0.75rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}

.badge-transit {
    background: rgba(10,132,255,0.15);
    color: #0A84FF;
    padding: 0.2rem 0.75rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}

.badge-cancelled {
    background: rgba(247,129,102,0.15);
    color: #F78166;
    padding: 0.2rem 0.75rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
}

.stat-num {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #0A84FF;
}

.success-box {
    background: rgba(63,185,80,0.08);
    border: 1px solid rgba(63,185,80,0.25);
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
}

.info-box {
    background: rgba(10,132,255,0.08);
    border: 1px solid rgba(10,132,255,0.2);
    border-radius: 10px;
    padding: 1rem;
    margin: 0.75rem 0;
    font-size: 0.9rem;
    color: #8B949E;
}

div[data-testid="stHorizontalBlock"] > div { gap: 1rem; }
</style>
""", unsafe_allow_html=True)

# ─── Data ──────────────────────────────────────────────────────────────────────
ORDER_FILE = "maji_orders.json"

SUPPLIERS = [
    {"id": 1, "name": "Mama Wanjiru Water", "area": "Huruma",   "phone": "0712 345 678", "price_20l": 50,  "rating": 4.8},
    {"id": 2, "name": "Kiprotich Supplies", "area": "Langas",   "phone": "0723 456 789", "price_20l": 45,  "rating": 4.6},
    {"id": 3, "name": "Pioneer Water Co.",  "area": "Pioneer",  "phone": "0734 567 890", "price_20l": 55,  "rating": 4.9},
    {"id": 4, "name": "Munyaka Fresh Water","area": "Munyaka",  "phone": "0745 678 901", "price_20l": 50,  "rating": 4.7},
    {"id": 5, "name": "Kapsoya Springs",    "area": "Kapsoya",  "phone": "0756 789 012", "price_20l": 48,  "rating": 4.5},
    {"id": 6, "name": "Eldoret CBD Water",  "area": "CBD",      "phone": "0767 890 123", "price_20l": 60,  "rating": 4.7},
]

AREAS   = [s["area"] for s in SUPPLIERS]
SIZES   = {"20 Litres (Jerry can)": 20, "50 Litres (Drum)": 50, "100 Litres (Large drum)": 100}
TIMES   = ["Morning (7AM – 12PM)", "Afternoon (12PM – 5PM)", "Evening (5PM – 8PM)", "As Soon As Possible"]
STATUSES = ["Pending", "In Transit", "Delivered", "Cancelled"]

def load_orders():
    if os.path.exists(ORDER_FILE):
        with open(ORDER_FILE) as f:
            return json.load(f)
    return []

def save_orders(orders):
    with open(ORDER_FILE, "w") as f:
        json.dump(orders, f, indent=2)

def get_supplier(area):
    return next((s for s in SUPPLIERS if s["area"] == area), SUPPLIERS[0])

def status_badge(status):
    cls = {"Pending": "badge-pending", "Delivered": "badge-delivered",
           "In Transit": "badge-transit", "Cancelled": "badge-cancelled"}.get(status, "badge-pending")
    return f'<span class="{cls}">{status}</span>'

# ─── Sidebar nav ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💧 MajiDelivery")
    st.markdown("<small style='color:#8B949E'>Eldoret, Kenya</small>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🚰 Order Water", "📦 Track Order", "🚚 Suppliers", "⚙️ Admin"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown("<small style='color:#8B949E'>📍 Serving Huruma · Langas<br>Pioneer · Munyaka · Kapsoya · CBD</small>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: HOME
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown("""
    <div class='hero-title'>
        Clean Water <span class='hero-blue'>Delivered</span><br>to Your Door 💧
    </div>
    <p style='color:#8B949E; font-size:1.1rem; margin-bottom:2rem;'>
        Order fresh water from trusted local suppliers in Eldoret.<br>
        Pay via M-Pesa. Fast &amp; reliable.
    </p>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Suppliers", "6+", "Verified")
    with c2:
        st.metric("Starting Price", "KES 45", "per 20L")
    with c3:
        st.metric("Delivery", "< 2hrs", "avg time")
    with c4:
        st.metric("Payment", "M-Pesa", "on delivery")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>How It Works</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E; margin-bottom:1.5rem;'>Order water in 3 simple steps</p>", unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    steps = [
        ("📱", "01", "Place Your Order", "Choose your area, quantity and delivery time in under 2 minutes."),
        ("🚚", "02", "Supplier Dispatches", "Your nearest verified water supplier receives and prepares the order."),
        ("💧", "03", "Delivered & Pay", "Water arrives at your door. Pay via M-Pesa on delivery."),
        ("⭐", "04", "Rate Experience", "Help us maintain quality by rating your delivery."),
    ]
    for col, (icon, num, title, desc) in zip([s1, s2, s3, s4], steps):
        with col:
            st.markdown(f"""
            <div class='maji-card'>
                <div style='font-family:Syne,sans-serif;font-size:2rem;font-weight:800;
                            color:rgba(10,132,255,0.2);line-height:1;'>{num}</div>
                <div style='font-size:1.8rem;margin:0.5rem 0;'>{icon}</div>
                <div style='font-family:Syne,sans-serif;font-weight:700;margin-bottom:0.4rem;'>{title}</div>
                <div style='color:#8B949E;font-size:0.88rem;line-height:1.6;'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background:rgba(10,132,255,0.07);border:1px solid rgba(10,132,255,0.2);
                border-radius:14px;padding:2rem;text-align:center;'>
        <div style='font-family:Syne,sans-serif;font-size:1.6rem;font-weight:700;margin-bottom:0.5rem;'>
            Ready to Order Clean Water?
        </div>
        <p style='color:#8B949E;'>
            Join hundreds of Eldoret residents getting water delivered to their door.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚰 Order Water Now", key="home_order"):
        st.session_state["_nav"] = "🚰 Order Water"
        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ORDER WATER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🚰 Order Water":
    st.markdown("<div class='section-title'>🚰 Order Water</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Fresh water delivered to your Eldoret home or office</p>", unsafe_allow_html=True)

    col_form, col_summary = st.columns([3, 2])

    with col_form:
        st.markdown("<div class='maji-card'>", unsafe_allow_html=True)
        name     = st.text_input("👤 Your Full Name", placeholder="e.g. John Kipchoge")
        phone    = st.text_input("📱 Phone Number (M-Pesa)", placeholder="e.g. 0712345678")
        area     = st.selectbox("📍 Your Area / Estate", AREAS)
        size_lbl = st.selectbox("🪣 Container Size", list(SIZES.keys()))
        qty      = st.number_input("🔢 Number of Containers", min_value=1, max_value=20, value=1, step=1)
        time_slot= st.selectbox("🕐 Preferred Delivery Time", TIMES)
        st.markdown("</div>", unsafe_allow_html=True)

    litres   = SIZES[size_lbl]
    supplier = get_supplier(area)
    total    = int(qty * (litres / 20) * supplier["price_20l"])
    commission = int(total * 0.10)

    with col_summary:
        st.markdown(f"""
        <div class='maji-card'>
            <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.1rem;margin-bottom:1.2rem;'>
                📋 Order Summary
            </div>
            <div style='display:flex;justify-content:space-between;margin-bottom:0.6rem;font-size:0.9rem;color:#8B949E;'>
                <span>Supplier</span><span style='color:#E6EDF3;font-weight:500;'>{supplier["name"]}</span>
            </div>
            <div style='display:flex;justify-content:space-between;margin-bottom:0.6rem;font-size:0.9rem;color:#8B949E;'>
                <span>Container size</span><span style='color:#E6EDF3;'>{litres}L</span>
            </div>
            <div style='display:flex;justify-content:space-between;margin-bottom:0.6rem;font-size:0.9rem;color:#8B949E;'>
                <span>Quantity</span><span style='color:#E6EDF3;'>{qty} container{"s" if qty > 1 else ""}</span>
            </div>
            <div style='display:flex;justify-content:space-between;margin-bottom:0.6rem;font-size:0.9rem;color:#8B949E;'>
                <span>Price per 20L</span><span style='color:#E6EDF3;'>KES {supplier["price_20l"]}</span>
            </div>
            <div style='display:flex;justify-content:space-between;margin-bottom:0.6rem;font-size:0.9rem;color:#8B949E;'>
                <span>Delivery time</span><span style='color:#E6EDF3;'>{time_slot.split("(")[0].strip()}</span>
            </div>
            <hr style='border-color:#30363D;margin:0.75rem 0;'>
            <div style='display:flex;justify-content:space-between;font-size:1.1rem;font-weight:700;'>
                <span>Total</span>
                <span style='color:#3FB950;'>KES {total}</span>
            </div>
            <div style='margin-top:1rem;background:rgba(63,185,80,0.08);border:1px solid rgba(63,185,80,0.2);
                        border-radius:8px;padding:0.75rem;text-align:center;font-size:0.85rem;color:#3FB950;'>
                📱 Pay via M-Pesa on delivery
            </div>
            <div style='margin-top:0.75rem;font-size:0.8rem;color:#8B949E;'>
                📞 Supplier: <strong style='color:#E6EDF3;'>{supplier["phone"]}</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("✅ Place Order", key="place_order"):
        if not name.strip():
            st.error("Please enter your name.")
        elif not phone.strip() or len(phone.strip()) < 10:
            st.error("Please enter a valid phone number.")
        else:
            orders = load_orders()
            new_order = {
                "id": len(orders) + 1,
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

            st.markdown(f"""
            <div class='success-box'>
                <div style='font-size:3rem;'>✅</div>
                <div style='font-family:Syne,sans-serif;font-size:1.8rem;font-weight:800;margin:0.5rem 0;'>
                    Order Confirmed!
                </div>
                <p style='color:#8B949E;'>Hi <strong style='color:#E6EDF3;'>{name}</strong>,
                your water is on its way!</p>
                <p style='color:#3FB950;font-size:1.2rem;font-weight:700;'>Order #{new_order["id"]}
                · KES {total}</p>
                <p style='color:#8B949E;font-size:0.9rem;'>
                    Supplier: <strong style='color:#E6EDF3;'>{supplier["name"]}</strong>
                    · {supplier["phone"]}
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.balloons()

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: TRACK ORDER
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📦 Track Order":
    st.markdown("<div class='section-title'>📦 Track Your Order</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Enter your phone number to see your orders</p>", unsafe_allow_html=True)

    phone_search = st.text_input("📱 Your M-Pesa Number", placeholder="e.g. 0712345678")

    if phone_search:
        orders = load_orders()
        my_orders = [o for o in orders if phone_search.strip() in o["phone"]]

        if my_orders:
            st.success(f"Found {len(my_orders)} order(s) for {phone_search}")
            for o in reversed(my_orders):
                col_info, col_status = st.columns([3, 1])
                with col_info:
                    st.markdown(f"""
                    <div class='maji-card'>
                        <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.05rem;margin-bottom:0.5rem;'>
                            Order #{o["id"]} — {o["quantity"]}× {o["litres"]}L &nbsp;
                            {status_badge(o["status"])}
                        </div>
                        <div style='color:#8B949E;font-size:0.88rem;margin-bottom:0.25rem;'>
                            📍 {o["area"]} &nbsp;·&nbsp; 🚚 {o["supplier"]["name"]}
                        </div>
                        <div style='color:#8B949E;font-size:0.88rem;margin-bottom:0.25rem;'>
                            🕐 {o["delivery_time"]} &nbsp;·&nbsp; 📅 {o["timestamp"]}
                        </div>
                        <div style='color:#3FB950;font-weight:700;margin-top:0.5rem;'>
                            Total: KES {o["total"]}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='maji-card' style='text-align:center;padding:3rem;'>
                <div style='font-size:3rem;margin-bottom:1rem;'>🔍</div>
                <p style='color:#8B949E;'>No orders found for <strong style='color:#E6EDF3;'>{phone_search}</strong></p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class='info-box'>
            💡 Enter the phone number you used when placing your order.
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: SUPPLIERS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🚚 Suppliers":
    st.markdown("<div class='section-title'>🚚 Our Suppliers</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Verified water suppliers across Eldoret</p>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    for i, s in enumerate(SUPPLIERS):
        col = col1 if i % 2 == 0 else col2
        stars = "⭐" * int(s["rating"]) + f" {s['rating']}"
        with col:
            st.markdown(f"""
            <div class='maji-card'>
                <div style='font-size:2.5rem;margin-bottom:0.75rem;'>💧</div>
                <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.15rem;
                            margin-bottom:0.4rem;'>{s["name"]}</div>
                <div style='color:#8B949E;font-size:0.88rem;margin-bottom:0.75rem;'>
                    📍 {s["area"]}, Eldoret
                </div>
                <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:0.75rem;'>
                    <div>
                        <div style='font-size:0.75rem;color:#8B949E;text-transform:uppercase;
                                    letter-spacing:0.05em;'>Price per 20L</div>
                        <div style='font-family:Syne,sans-serif;font-weight:700;font-size:1.4rem;
                                    color:#0A84FF;'>KES {s["price_20l"]}</div>
                    </div>
                    <span class='badge-delivered'>Available</span>
                </div>
                <div style='color:#8B949E;font-size:0.85rem;margin-bottom:0.25rem;'>
                    📱 {s["phone"]}
                </div>
                <div style='color:#8B949E;font-size:0.85rem;'>{stars}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background:rgba(10,132,255,0.06);border:1px solid rgba(10,132,255,0.15);
                border-radius:12px;padding:2rem;text-align:center;'>
        <div style='font-family:Syne,sans-serif;font-size:1.2rem;font-weight:700;margin-bottom:0.5rem;'>
            Are you a water supplier in Eldoret?
        </div>
        <p style='color:#8B949E;'>Join our platform and reach more customers in your area.</p>
        <p style='color:#0A84FF;font-weight:600;'>📧 suppliers@majidelivery.co.ke</p>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ADMIN
# ══════════════════════════════════════════════════════════════════════════════
elif page == "⚙️ Admin":
    st.markdown("<div class='section-title'>⚙️ Admin Dashboard</div>", unsafe_allow_html=True)
    st.markdown("<p style='color:#8B949E;margin-bottom:1.5rem;'>Manage all orders and track revenue</p>", unsafe_allow_html=True)

    orders = load_orders()

    total_orders = len(orders)
    pending   = len([o for o in orders if o["status"] == "Pending"])
    in_transit= len([o for o in orders if o["status"] == "In Transit"])
    delivered = len([o for o in orders if o["status"] == "Delivered"])
    revenue   = int(sum(o.get("total", 0) * 0.10 for o in orders))

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("📦 Total Orders",  total_orders)
    c2.metric("⏳ Pending",       pending)
    c3.metric("🚚 In Transit",    in_transit)
    c4.metric("✅ Delivered",     delivered)
    c5.metric("💰 Commission",    f"KES {revenue}")

    st.markdown("<br>", unsafe_allow_html=True)

    if orders:
        st.markdown("<div class='section-title' style='font-size:1.1rem;'>All Orders</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

        for o in reversed(orders):
            with st.expander(f"Order #{o['id']} — {o['customer_name']} | {o['area']} | KES {o['total']} | {o['status']}"):
                col_details, col_action = st.columns([3, 1])

                with col_details:
                    st.markdown(f"""
                    <div style='font-size:0.9rem;line-height:2;'>
                        <b>Customer:</b> {o["customer_name"]}<br>
                        <b>Phone:</b> {o["phone"]}<br>
                        <b>Area:</b> {o["area"]}<br>
                        <b>Order:</b> {o["quantity"]}× {o["litres"]}L<br>
                        <b>Delivery Time:</b> {o["delivery_time"]}<br>
                        <b>Supplier:</b> {o["supplier"]["name"]} · {o["supplier"]["phone"]}<br>
                        <b>Total:</b> <span style='color:#3FB950;font-weight:700;'>KES {o["total"]}</span><br>
                        <b>Placed:</b> {o["timestamp"]}<br>
                        <b>Status:</b> {status_badge(o["status"])}
                    </div>
                    """, unsafe_allow_html=True)

                with col_action:
                    new_status = st.selectbox(
                        "Update Status",
                        STATUSES,
                        index=STATUSES.index(o["status"]),
                        key=f"status_{o['id']}"
                    )
                    if st.button("💾 Save", key=f"save_{o['id']}"):
                        for order in orders:
                            if order["id"] == o["id"]:
                                order["status"] = new_status
                        save_orders(orders)
                        st.success(f"Updated to {new_status}!")
                        st.rerun()
    else:
        st.markdown("""
        <div class='maji-card' style='text-align:center;padding:3rem;'>
            <div style='font-size:3rem;margin-bottom:1rem;'>📭</div>
            <p style='color:#8B949E;'>No orders yet. Share the app to get started!</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>")
    with st.expander("🗑️ Clear All Orders (Admin Only)"):
        if st.button("⚠️ Delete All Orders", key="clear_all"):
            save_orders([])
            st.success("All orders cleared!")
            st.rerun()
