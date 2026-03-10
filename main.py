import streamlit as st
import pandas as pd

# Set page config
st.set_page_config(page_title="Pasig Rescue Animal App 🐾🚑", layout="wide")
st.toast("Welcome to Pasig Rescue Finder!", icon="🐶")

# Image URLs (Publicly hosted)
URL_HOME_DOG = "rescue 2.jpg"
URL_ADOPT_DOG = "adopt 1.jpg"
URL_ADOPT_CAT = "adopt 2.jpg"
URL_ABOUT_RESCUE = "about.jpg"

# Sidebar navigation
st.sidebar.title("🐾 Navigation")
page = st.sidebar.radio("Go to", ["Home", "Report Animal", "Adopt", "Statistics", "About"])

st.sidebar.divider()
st.sidebar.header("Settings")
theme_color = st.sidebar.color_picker("App Accent Color", "#ff4b4b")
show_tips = st.sidebar.checkbox("Show rescue tips", True)

# HOME PAGE
if page == "Home":
    st.title("Pasig Rescue Animal Finder")
    st.image(URL_HOME_DOG, caption="Community rescue support in Pasig", use_container_width=True)

    st.info("A community tool that helps residents report stray or injured animals and connect them with volunteers.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Animals Reported", 42, "+5")
    col2.metric("Animals Adopted", 18, "+2")
    col3.metric("Active Volunteers", 12)

    st.write("Current Community Goal")
    st.progress(60)

    st.header("Recent Rescue Reports")
    data = pd.DataFrame({
        "Animal": ["Dog", "Cat", "Dog"],
        "Condition": ["Injured", "Healthy", "Hungry"],
        "Location": ["Ortigas", "Rosario", "Kapitolyo"],
        "lat": [14.5869, 14.5894, 14.5714],
        "lon": [121.0614, 121.0911, 121.0589]
    })

    col_data, col_map = st.columns([1, 1])
    with col_data:
        st.dataframe(data[["Animal", "Condition", "Location"]], use_container_width=True)
    with col_map:
        st.map(data[['lat', 'lon']])

# REPORT PAGE
elif page == "Report Animal":
    st.header("📝 Report a Rescue Animal")
    
    # Using st.form prevents the app from rerunning on every text input
    with st.form("rescue_report_form"):
        animal_name = st.text_input("Animal Name or Short Description")
        
        c1, c2 = st.columns(2)
        animal_type = c1.selectbox("Animal Type", ["Dog", "Cat", "Bird", "Other"])
        condition = c2.radio("Animal Condition", ["Healthy", "Injured", "Hungry", "Abandoned"])
        
        urgency = st.slider("Urgency Level", 1, 10, 5)
        location = st.text_input("Exact Location in Pasig")
        barangay = st.selectbox("Barangay", ["Rosario", "Kapitolyo", "Ugong", "San Joaquin", "Maybunga"])

        seen_date = st.date_input("Date Seen")
        notes = st.text_area("Additional Notes (Appearance, behavior, etc.)")
        
        photo = st.file_uploader("Upload animal photo (Optional)")
        agree = st.checkbox("I confirm this report is accurate")
        
        submit = st.form_submit_button("Submit Report")

        if submit:
            if agree:
                st.success("✅ Rescue report submitted successfully. Volunteers have been notified.")
                st.balloons()
            else:
                st.warning("⚠️ Please confirm the report by checking the box.")

# ADOPT PAGE
elif page == "Adopt":
    st.header("🏠 Adopt a Rescue Animal")

    tab1, tab2 = st.tabs(["Dogs", "Cats"])

    with tab1:
        st.subheader("Available Rescue Dogs")
        st.image(URL_ADOPT_DOG, use_container_width=True)
        st.write("These dogs are currently looking for loving homes in Pasig.")
        st.warning("Please coordinate with local shelters for a safe meet-and-greet.")

    with tab2:
        st.subheader("Available Rescue Cats")
        st.image(URL_ADOPT_CAT, use_container_width=True)
        st.write("Friendly cats ready for their forever families.")
        st.warning("Please coordinate with local shelters for a safe meet-and-greet.")

    st.download_button(
        "Download Adoption Guide (PDF)",
        data="Guide for adopting rescue animals responsibly in Pasig City.",
        file_name="adoption_guide.txt"
    )

# STATISTICS PAGE
elif page == "Statistics":
    st.header("📊 Community Rescue Statistics")

    df = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr"],
        "Reports": [12, 18, 9, 15]
    })

    st.bar_chart(df.set_index("Month"))
    st.write("Monthly data breakdown of reported strays:")
    st.table(df)

# ABOUT PAGE
elif page == "About":
    st.header("📖 About Pasig Rescue Animal Finder")
    
    st.image(URL_ABOUT_RESCUE, caption="Connecting Pasig residents with animal rescuers.", use_container_width=True)

    st.divider()

    # Section 1: Introduction & Use-Case
    st.subheader("Project Overview & Use-Case")
    st.write(
        "Pasig Rescue Animal Finder is a community-focused application designed to help residents "
        "report stray, injured, or abandoned animals within Pasig City. The main use-case of the "
        "application is to provide a simple and accessible platform where people can quickly report "
        "animals that may need rescue or assistance. By mapping these reports, the application helps "
        "rescuers and volunteers identify locations where animals require help, allowing faster "
        "response and coordination."
    )

    # Section 2: Target Users
    st.subheader("Target Users")
    st.write(
        "The target users of the application include residents of Pasig City, animal welfare volunteers, "
        "rescue groups, and local authorities involved in animal care and control. Community members "
        "can participate by reporting animals they encounter, while rescuers and volunteers can use "
        "the platform to locate and respond to these reports."
    )

    # Section 3: Data Inputs
    st.subheader("Application Inputs")
    st.write(
        "The application collects several inputs from users when submitting a report. These inputs "
        "may include:"
    )
    st.info("""
    * **Location:** The specific area in Pasig where the animal was sighted.
    * **Description:** Details about the animal's breed, color, or size.
    * **Condition:** Current status (e.g., injured, stray, or abandoned).
    * **Additional Notes:** Context that may help rescuers understand the situation.
    * **Images:** Optional photos to better identify the animal.
    """)

    # Section 4: System Outputs
    st.subheader("Application Outputs")
    st.write(
        "Based on the submitted information, the application provides outputs such as a **mapped "
        "visualization** of reported animals, a **list of reported cases**, and **summarized statistics** "
        "showing the number of reports in the area. These outputs help rescuers prioritize cases and "
        "give the community a clearer picture of animal welfare concerns within Pasig City."
    )

    if show_tips:
        st.sidebar.info("💡 **Quick Tip:** Detailed descriptions in your report help rescuers bring the right equipment (like crates or first aid).")