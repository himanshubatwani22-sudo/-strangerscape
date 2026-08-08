import streamlit as st
import os

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="StrangerScape",
    page_icon=":compass:",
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
    background-color:#f8f9fa;
}

h1{
    color:#0d6efd;
    text-align:center;
}

h2{
    color:#0d6efd;
}

h3{
    color:#198754;
}

div.stButton > button{
    background:#0d6efd;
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
if os.path.exists("images/logo.png"):
    st.sidebar.image("images/logo.png", use_container_width=True)
else:
    st.sidebar.markdown("## StrangerScape")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Destinations",
        "About",
        "Contact"
    ]
)

# ----------------------------
# HOME PAGE
# ----------------------------
if menu == "Home":

    st.title("StrangerScape")
    st.subheader("Travel Together, Explore Together")

    st.image("images/india_banner.jpg", use_container_width=True)

    st.write("""
Welcome to **StrangerScape**!

StrangerScape is a travel platform where solo travellers, friends,
families and groups can discover amazing destinations across India.

Choose your favourite place, book your trip and enjoy unforgettable memories.
""")

    st.markdown("---")

    st.header("Why Choose StrangerScape?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Affordable")
        st.write("Budget friendly trips for everyone.")

    with col2:
        st.subheader("Safe Travel")
        st.write("Safe and comfortable travelling experience.")

    with col3:
        st.subheader("Group Trips")
        st.write("Travel with 5, 10, 15 or 20 people.")

    st.markdown("---")

    st.header("StrangerScape Statistics")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Destinations", "6")

    with c2:
        st.metric("Happy Travellers", "500+")

    with c3:
        st.metric("Rating", "4.8")

    with c4:
        st.metric("Support", "24x7")

    st.markdown("---")

    st.header("Travel Tips")

    st.info("""
- Carry a valid ID proof.
- Book your trip in advance.
- Carry light luggage.
- Keep emergency contact numbers.
- Follow local travel guidelines.
""")

# ----------------------------
# DESTINATIONS
# ----------------------------
elif menu == "Destinations":

    st.title("Popular Destinations")
    st.write("Choose your favourite destination and click Book Now.")
    st.markdown("---")

    search = st.text_input("Search Destination")
    if search:
        st.info(f"Showing results for: {search}")

    st.markdown("---")

    st.selectbox(
        "Sort Packages By",
        [
            "Popularity",
            "Price (Low to High)",
            "Price (High to Low)",
            "Rating"
        ]
    )

    st.markdown("---")

    # ---------------- Manali & Goa ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.image("images/manali.jpg", use_container_width=True)
        st.subheader("Manali")
        st.write("Location: Himachal Pradesh")
        st.write("Rating: 4.8")
        st.write("Starting From: Rs 8,000")
        st.write("Duration: 5 Days / 4 Nights")

        if st.button("Book Manali"):
            st.session_state.selected_place = "Manali"

    with col2:
        st.image("images/goa.jpg", use_container_width=True)
        st.subheader("Goa")
        st.write("Location: Goa")
        st.write("Rating: 4.7")
        st.write("Starting From: Rs 7,000")
        st.write("Duration: 4 Days / 3 Nights")

        if st.button("Book Goa"):
            st.session_state.selected_place = "Goa"

    st.divider()

    # ---------------- Jaipur & Kashmir ----------------
    col3, col4 = st.columns(2)

    with col3:
        st.image("images/jaipur.jpg", use_container_width=True)
        st.subheader("Jaipur")
        st.write("Location: Rajasthan")
        st.write("Rating: 4.6")
        st.write("Starting From: Rs 6,000")
        st.write("Duration: 3 Days / 2 Nights")

        if st.button("Book Jaipur"):
            st.session_state.selected_place = "Jaipur"

    with col4:
        st.image("images/kashmir.jpg", use_container_width=True)
        st.subheader("Kashmir")
        st.write("Location: Jammu & Kashmir")
        st.write("Rating: 4.9")
        st.write("Starting From: Rs 12,000")
        st.write("Duration: 6 Days / 5 Nights")

        if st.button("Book Kashmir"):
            st.session_state.selected_place = "Kashmir"

    st.divider()

    # ---------------- Kerala & Udaipur ----------------
    col5, col6 = st.columns(2)

    with col5:
        st.image("images/kerala.jpg", use_container_width=True)
        st.subheader("Kerala")
        st.write("Location: Kerala")
        st.write("Rating: 4.8")
        st.write("Starting From: Rs 9,000")
        st.write("Duration: 5 Days / 4 Nights")

        if st.button("Book Kerala"):
            st.session_state.selected_place = "Kerala"

    with col6:
        st.image("images/udaipur.jpg", use_container_width=True)
        st.subheader("Udaipur")
        st.write("Location: Rajasthan")
        st.write("Rating: 4.7")
        st.write("Starting From: Rs 8,500")
        st.write("Duration: 4 Days / 3 Nights")

        if st.button("Book Udaipur"):
            st.session_state.selected_place = "Udaipur"

    # ---------------- Booking Form ----------------
    if st.session_state.selected_place != "":

        st.markdown("---")
        st.header("Book Your Trip")

        st.success(f"Selected Destination: {st.session_state.selected_place}")

        name = st.text_input("Full Name")
        phone = st.text_input("Contact Number")
        email = st.text_input("Email (Optional)")
        city = st.text_input("City")
        people = st.selectbox(
            "Number of Travellers",
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20]
        )
        travel_date = st.date_input("Travel Date")
        message = st.text_area("Special Request")

        if st.button("Confirm Booking"):

            st.success("Booking Confirmed Successfully!")

            st.markdown("---")
            st.subheader("Booking Summary")

            st.write("**Destination:**", st.session_state.selected_place)
            st.write("**Name:**", name)
            st.write("**Contact Number:**", phone)
            st.write("**Email:**", email)
            st.write("**City:**", city)
            st.write("**Travellers:**", people)
            st.write("**Travel Date:**", travel_date)
            st.write("**Special Request:**", message)

            st.info("Our team will contact you within 24 hours.")

# ----------------------------
# ABOUT PAGE
# ----------------------------
elif menu == "About":

    st.title("About StrangerScape")

    st.write("""
    ### Welcome to StrangerScape

StrangerScape is a travel website created to help people discover beautiful tourist destinations across India.

Whether you are travelling with friends, family, or in a group, we provide affordable travel packages and unforgettable experiences.
""")

    st.markdown("---")
    st.header("Our Mission")
    st.write("""
Our mission is to make travelling simple, affordable and enjoyable for everyone.
""")

    st.markdown("---")
    st.header("Why Choose Us?")
    st.write("- Affordable Packages")
    st.write("- Trusted Destinations")
    st.write("- Safe Travel")
    st.write("- Friendly Support")
    st.write("- Group Tours")

    st.markdown("---")
    st.header("Company Statistics")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Destinations", "6+")

    with c2:
        st.metric("Happy Customers", "500+")

    with c3:
        st.metric("Rating", "4.8")

# ----------------------------
# CONTACT PAGE
# ----------------------------
elif menu == "Contact":

    st.title("Contact StrangerScape")
    st.write("We would love to hear from you!")

    name = st.text_input("Full Name")
    phone = st.text_input("Contact Number")
    email = st.text_input("Email")
    message = st.text_area("Your Message")

    if st.button("Send Message"):
        st.success("Thank you! Your message has been received.")

    st.markdown("---")
    st.subheader("Office Address")
    st.write("""
StrangerScape Travel Services

Kota, Rajasthan

India
""")

    st.subheader("Contact Details")
    st.write("Phone: +91 9876543210")
    st.write("Email: contact@strangerscape.com")
    st.write("Website: www.strangerscape.com")
