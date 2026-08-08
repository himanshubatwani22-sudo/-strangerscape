import streamlit as st

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="Blocwave",
    page_icon="🛡️",
    layout="wide"
)

# ----------------------------
# Session State
# ----------------------------
if "selected_place" not in st.session_state:
    st.session_state.selected_place = ""

# ----------------------------
# Custom Style
# ----------------------------
st.markdown("""
<style>

.main{
    background-color:#0f1217;
}

h1{
    color:#1b7e6b;
    text-align:center;
}

h2{
    color:#1b7e6b;
}

h3{
    color:#198754;
}

div.stButton > button{
    background:#1b7e6b;
    color:white;
    border-radius:8px;
    width:180px;
    height:45px;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Sidebar
# ----------------------------
menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "ℹ️ About",
        "⚠️ Problem",
        "👥 Audience",
        "📞 Contact"
    ]
)

# ----------------------------
# HOME PAGE
# ----------------------------
if menu == "🏠 Home":

    st.title("🛡️ Blocwave")
    st.subheader("Guarding You From The Invisible")

    st.image("images/5.png", use_container_width=True)

    st.write("""
Welcome to **Blocwave**!

Blocwave is an anti-radiation smartphone case that actually works –
it blocks EMF radiation on the body side without killing your phone signal.

Real protection, without messing with your phone's performance.
""")

    st.markdown("---")

    st.header("🌟 Why Choose Blocwave?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🛡️ Directional Shielding")
        st.write("Blocks radiation on the body side, keeps signal clear.")

    with col2:
        st.subheader("❄️ Active Cooling")
        st.write("Graphite + cork layer keeps phone cool, no overheating.")

    with col3:
        st.subheader("📶 No Signal Drop")
        st.write("Precision antenna cut-outs keep call quality perfect.")

    st.markdown("---")

    st.header("📊 Blocwave Statistics")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Radiation Blocked", "94.7%")

    with c2:
        st.metric("Signal Loss", "<1dB")

    with c3:
        st.metric("Case Temperature", "28°C")

    with c4:
        st.metric("Team", "The Defenders")

    st.markdown("---")

    st.header("🧳 Safety Tips")

    st.info("""
✔ Keep phone away from body when possible.

✔ Use speaker or headphones for long calls.

✔ Avoid sleeping with phone near your head.

✔ Choose a case that shields without blocking signal.

✔ Give your device breaks during heavy use.
""")

# ----------------------------
# ABOUT PAGE
# ----------------------------
elif menu == "ℹ️ About":

    st.title("ℹ️ About Blocwave")
    st.image("images/7.png", use_container_width=True)

    st.write("""
    ### Who We Are

We are **The Defenders**, a small team of students and tech enthusiasts
who noticed a gap – people are worried about phone radiation but most
cases either do nothing or kill your signal. So we built Blocwave.

We combine actual Faraday shielding (not stickers) with smart cooling
and sustainable cork. No hype, just honest engineering.
""")

    st.markdown("---")
    st.header("🎯 Our Mission")
    st.write("""
Give you real protection without messing with your phone's performance.
We're based in India and want to make safe phone use accessible to
everyone – especially families, expecting moms, and heavy phone users.
""")

    st.markdown("---")
    st.header("⭐ Why Choose Us?")
    st.write("✅ Real Faraday Shielding")
    st.write("✅ No Signal Loss")
    st.write("✅ Active Cooling")
    st.write("✅ Sustainable Materials")
    st.write("✅ Honest Engineering")

    st.markdown("---")
    st.header("📊 Team Stats")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Pages Built", "7")

    with c2:
        st.metric("Shielding", "94.7%")

    with c3:
        st.metric("Cooler By", "4°C")

# ----------------------------
# PROBLEM PAGE
# ----------------------------
elif menu == "⚠️ Problem":

    st.title("⚠️ The Real Problems With Phone Radiation")
    st.markdown("---")

    search = st.text_input("🔍 Search a Concern")
    if search:
        st.info(f"Showing results for: {search}")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧬 Possible Carcinogenic Risk")
        st.write("📍 WHO Classification")
        st.write("⚠️ Risk Level : Possibly Carcinogenic")
        st.write("Long-term exposure may cause cellular stress.")

        if st.button("Learn More: Carcinogenic Risk"):
            st.session_state.selected_place = "Carcinogenic Risk"

        st.divider()

        st.subheader("👶 Reproductive & Pregnancy Sensitivity")
        st.write("📍 Affects Men & Pregnant Women")
        st.write("⚠️ Risk Level : High")
        st.write("Children and pregnant women absorb 2-3x more radiation.")

        if st.button("Learn More: Reproductive Sensitivity"):
            st.session_state.selected_place = "Reproductive Sensitivity"

    with col2:
        st.subheader("📡 Radiation Boosting From Bad Cases")
        st.write("📍 Common Case Design Flaw")
        st.write("⚠️ Risk Level : Moderate")
        st.write("Many \"shielding\" cases block antennas, making phones boost power.")

        if st.button("Learn More: Radiation Boosting"):
            st.session_state.selected_place = "Radiation Boosting"

        st.divider()

        st.subheader("🔥 Heat Retention")
        st.write("📍 Ordinary Cases")
        st.write("⚠️ Risk Level : Low")
        st.write("Trapped heat degrades battery and comfort.")

        if st.button("Learn More: Heat Retention"):
            st.session_state.selected_place = "Heat Retention"

    # ---------------- Details Form ----------------
    if st.session_state.selected_place != "":

        st.markdown("---")
        st.header("📋 Get More Details")

        st.success(f"Selected Concern : {st.session_state.selected_place}")

        name = st.text_input("Full Name")
        email = st.text_input("Email (Optional)")
        message = st.text_area("Your Question")

        if st.button("Submit"):
            st.balloons()
            st.success("🎉 Request Submitted Successfully!")
            st.write("**Concern:**", st.session_state.selected_place)
            st.write("**Name:**", name)
            st.write("**Email:**", email)
            st.write("**Question:**", message)
            st.info("Our team will get back to you within 24 hours.")

# ----------------------------
# AUDIENCE PAGE
# ----------------------------
elif menu == "👥 Audience":

    st.title("👥 Who Needs Blocwave?")
    st.write("We've designed our case for people who care about their health.")
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👪 Health-Conscious Families")
        st.write("📍 Parents & Expectant Mothers")
        st.write("⭐ 2-3x more vulnerable")
        st.write("Worried about kids' 5G exposure during classes and gaming.")

        st.divider()

        st.subheader("💼 Tech-Intensive Youth & Remote Pros")
        st.write("📍 Gamers & Remote Workers")
        st.write("⭐ 8+ hours screen time")
        st.write("People on calls all day who keep phones close.")

    with col2:
        st.subheader("🧑 Men Concerned About Fertility")
        st.write("📍 Young Men")
        st.write("⭐ 40% reduction in motility studies")
        st.write("Want a simple preventive step.")

        st.divider()

        st.subheader("🏢 Corporate Wellness")
        st.write("📍 Dense-City Companies")
        st.write("⭐ 5G ready")
        st.write("Wellness perks for employees in high-exposure zones.")

# ----------------------------
# CONTACT PAGE
# ----------------------------
elif menu == "📞 Contact":

    st.title("📞 Contact Blocwave")
    st.write("We would love to hear from you!")

    name = st.text_input("Full Name")
    phone = st.text_input("Contact Number")
    email = st.text_input("Email")
    message = st.text_area("Your Message")

    if st.button("Send Message"):
        st.success("✅ Thank you! Your message has been received.")

    st.markdown("---")
    st.image("images/9.png", width=250)

    st.subheader("📍 Team Address")
    st.write("""
The Defenders – Blocwave

India
""")

    st.subheader("☎ Contact Details")
    st.write("🌐 blockwave01.netlify.app")
