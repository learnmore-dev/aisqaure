
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Smart Multi-Service Platform",
    page_icon="🏙️",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 0;
    }
    .subtitle {
        color: #666;
        margin-bottom: 25px;
    }
    .metric-card {
        padding: 18px;
        border-radius: 12px;
        background: #f7f7f7;
        border: 1px solid #e5e5e5;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
services = pd.DataFrame({
    "Service": ["Hospital", "Restaurant", "College", "Transportation"],
    "Bookings": [42, 31, 18, 27],
    "Revenue": [34220, 3100, 21240, 42500]
})

locations = pd.DataFrame({
    "Location": ["Whitefield", "MG Road", "JP Nagar", "BTM Layout", "Shivajinagar"],
    "Bookings": [35, 22, 28, 19, 14]
})

bookings = pd.DataFrame({
    "Booking ID": ["B001", "B002", "B003", "B004", "B005", "B006"],
    "Customer": ["Priya", "Rahul", "Ananya", "Aman", "Neha", "Riya"],
    "Service": ["Hospital", "Restaurant", "College", "Transportation", "Hospital", "Restaurant"],
    "Location": ["Whitefield", "JP Nagar", "BTM Layout", "MG Road", "Shivajinagar", "Whitefield"],
    "Status": ["Confirmed", "Confirmed", "Pending", "Confirmed", "Cancelled", "Confirmed"],
    "Amount": [944, 118, 1180, 1500, 590, 118]
})

# ---------------- SIDEBAR ----------------
st.sidebar.title("🏙️ Smart Platform")
st.sidebar.caption("Multi-Service Management Dashboard")

role = st.sidebar.selectbox(
    "Dashboard Role",
    ["Customer Dashboard", "Business Administration", "Super Administration"]
)

# =========================================================
# CUSTOMER DASHBOARD
# =========================================================
if role == "Customer Dashboard":

    st.markdown('<p class="main-title">👤 Customer Dashboard</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Book and manage hospital, restaurant, college and transportation services.</p>',
        unsafe_allow_html=True
    )

    # Profile
    with st.expander("👤 My Profile", expanded=True):
        c1, c2, c3 = st.columns(3)
        c1.write("**Name:** Priya")
        c2.write("**Email:** priya@example.com")
        c3.write("**Account:** Active")

    st.divider()

    # Service selection
    st.subheader("🔎 Find a Service")

    c1, c2, c3 = st.columns(3)

    with c1:
        service = st.selectbox(
            "Select Service",
            ["Hospital", "Restaurant", "College", "Transportation"]
        )

    with c2:
        location = st.selectbox(
            "Select Location",
            ["Whitefield", "MG Road", "JP Nagar", "BTM Layout", "Shivajinagar"]
        )

    with c3:
        date = st.date_input("Booking Date")

    # Service-specific options
    if service == "Hospital":
        options = {
            "Apollo Hospital": 800,
            "Max Hospital": 900,
            "Fortis Hospital": 500,
            "Asha Hospital": 300
        }
        selected = st.selectbox("Select Hospital", list(options.keys()))
        base_price = options[selected]

    elif service == "Restaurant":
        options = {
            "Asha Tiffins": 100,
            "Santusti": 100,
            "Chak Le India": 0,
            "Passport to Bangkok": 0
        }
        selected = st.selectbox("Select Restaurant", list(options.keys()))
        base_price = options[selected]

    elif service == "College":
        selected = st.selectbox(
            "Select College",
            ["Christ University", "Presidency College"]
        )
        mode = st.radio("Choose Facility", ["Online Classes", "Classroom"])
        base_price = 1000 if mode == "Online Classes" else 800

    else:
        selected = st.selectbox(
            "Select Destination",
            ["Mysore", "Chennai", "Hyderabad"]
        )

        transport = st.radio("Transportation", ["Bus", "Cab"])

        prices = {
            "Mysore": {"Bus": 1000, "Cab": 1500},
            "Chennai": {"Bus": 2000, "Cab": 3500},
            "Hyderabad": {"Bus": 1500, "Cab": 2500}
        }

        base_price = prices[selected][transport]

    gst = base_price * 0.18
    total = base_price + gst

    st.info(f"Selected: **{selected}** | Location: **{location}** | Date: **{date}**")

    p1, p2, p3 = st.columns(3)
    p1.metric("Base Price", f"₹{base_price:,.0f}")
    p2.metric("GST (18%)", f"₹{gst:,.0f}")
    p3.metric("Total", f"₹{total:,.0f}")

    if st.button("💳 Confirm & Pay", type="primary"):
        st.success(f"Booking confirmed for {selected} on {date}. Total: ₹{total:,.0f}")

    st.divider()

    # Existing bookings
    st.subheader("📋 My Bookings")
    st.dataframe(
        bookings[["Booking ID", "Service", "Location", "Status", "Amount"]],
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# BUSINESS ADMINISTRATION
# =========================================================
elif role == "Business Administration":

    st.markdown('<p class="main-title">🏢 Business Administration</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Register and monitor your business/service.</p>',
        unsafe_allow_html=True
    )

    # Registration
    st.subheader("📝 Business Registration")

    with st.form("business_form"):
        c1, c2 = st.columns(2)

        with c1:
            business_type = st.selectbox(
                "Business Type",
                ["Hospital", "Restaurant", "College", "Transportation"]
            )
            business_name = st.text_input("Business Name")
            description = st.text_area("Business Description")
            contact = st.text_input("Contact Details")

        with c2:
            branches = st.number_input("Number of Outlets", min_value=1, value=1)
            city = st.text_input("City", value="Bangalore")
            area = st.selectbox(
                "Area",
                ["Whitefield", "MG Road", "JP Nagar", "BTM Layout", "Shivajinagar"]
            )
            price = st.number_input("Starting Price", min_value=0, value=500)

        submitted = st.form_submit_button("Register Business", type="primary")

        if submitted:
            st.success(f"{business_name or business_type} registered successfully!")

    st.divider()

    # Business KPIs
    st.subheader("📊 Business Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Bookings", "118", "+12%")
    c2.metric("Revenue", "₹1,11,060", "+8.4%")
    c3.metric("Branches", "6", "+1")
    c4.metric("Customer Rating", "4.6 ⭐", "+0.2")

    st.divider()

    # Charts
    c1, c2 = st.columns(2)

    with c1:
        fig = px.bar(
            services,
            x="Service",
            y="Bookings",
            title="Bookings by Service"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.pie(
            services,
            names="Service",
            values="Revenue",
            title="Revenue Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

# =========================================================
# SUPER ADMINISTRATION
# =========================================================
else:

    st.markdown('<p class="main-title">🛡️ Super Administration Dashboard</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Central control panel for the entire Smart Multi-Service Platform.</p>',
        unsafe_allow_html=True
    )

    # KPIs
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("👥 Total Users", "1,248", "+14%")
    c2.metric("🏢 Businesses", "86", "+7%")
    c3.metric("📋 Bookings", "1,842", "+18%")
    c4.metric("💰 Revenue", "₹18.6L", "+11%")

    st.divider()

    # Service management
    st.subheader("⚙️ Manage Services")

    service_table = pd.DataFrame({
        "Service": ["Hospital", "Restaurant", "College", "Transportation"],
        "Active Businesses": [24, 31, 12, 19],
        "Bookings": [620, 410, 280, 532],
        "Status": ["Active", "Active", "Active", "Active"]
    })

    st.dataframe(
        service_table,
        use_container_width=True,
        hide_index=True
    )

    # Charts
    c1, c2 = st.columns(2)

    with c1:
        fig = px.bar(
            service_table,
            x="Service",
            y="Bookings",
            title="Platform Bookings by Service"
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = px.bar(
            locations,
            x="Location",
            y="Bookings",
            title="Bookings by Location"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Booking monitoring
    st.subheader("📋 Recent Bookings")

    status_filter = st.multiselect(
        "Filter by Status",
        bookings["Status"].unique(),
        default=list(bookings["Status"].unique())
    )

    filtered = bookings[bookings["Status"].isin(status_filter)]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Service controls
    st.subheader("🔧 Platform Controls")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if st.button("🏥 Manage Hospitals"):
            st.info("Hospital management opened.")

    with c2:
        if st.button("🍽️ Manage Restaurants"):
            st.info("Restaurant management opened.")

    with c3:
        if st.button("🎓 Manage Colleges"):
            st.info("College management opened.")

    with c4:
        if st.button("🚌 Manage Transport"):
            st.info("Transportation management opened.")

# ---------------- FOOTER ----------------
st.divider()
st.caption("Smart Multi-Service Platform • Dashboard Prototype")
