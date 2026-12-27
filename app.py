
import streamlit as st
import sqlite3

# --------------------------------
# Database Connection
# --------------------------------

def create_database():
    conn = sqlite3.connect("soil_records.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS soil_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer TEXT,
            village TEXT,
            ph REAL,
            nitrogen REAL,
            phosphorus REAL,
            potassium REAL,
            recommended_crops TEXT,
            report_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


create_database()


# Function to save farmer soil records
def save_record(farmer, village, ph, nitrogen,
                phosphorus, potassium, crop):

    conn = sqlite3.connect("soil_records.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO soil_reports
        (farmer, village, ph, nitrogen,
         phosphorus, potassium, recommended_crops)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (farmer, village, ph, nitrogen,
          phosphorus, potassium, crop))

    conn.commit()
    conn.close()


# --------------------------------
# Smart Soil Laboratory Management System
# --------------------------------

st.set_page_config(
    page_title="Smart Soil Laboratory",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Smart Soil Laboratory Management System")
st.caption("Enter farmer details and soil nutrient values.")

st.divider()

st.write("### Farmer Information")

# Input form
with st.form("soil_analysis_form"):

    farmer = st.text_input(
        "Farmer Name",
        placeholder="Enter farmer name"
    )

    village = st.text_input(
        "Village",
        placeholder="Enter village"
    )

    st.write("### Soil Parameters")

    ph = st.number_input(
        "Soil pH",
        min_value=0.0,
        max_value=14.0,
        value=6.5,
        step=0.1
    )

    nitrogen = st.number_input(
        "Nitrogen (N)",
        min_value=0.0,
        value=0.0
    )

    phosphorus = st.number_input(
        "Phosphorus (P)",
        min_value=0.0,
        value=0.0
    )

    potassium = st.number_input(
        "Potassium (K)",
        min_value=0.0,
        value=0.0
    )

    analyze = st.form_submit_button(
        "🔍 Analyze Soil",
        use_container_width=True
    )


# --------------------------------
# Soil Analysis
# --------------------------------

if analyze:

    if not farmer.strip() or not village.strip():

        st.error("Please enter the farmer name and village.")

    else:

        # Crop recommendation
        if 6.0 <= ph <= 7.5:
            crop = "Wheat, Sugarcane, Cotton"

        elif ph > 7.5:
            crop = "Barley, Mustard"

        else:
            crop = "Rice, Potato"

        # Save farmer record
        save_record(
            farmer,
            village,
            ph,
            nitrogen,
            phosphorus,
            potassium,
            crop
        )

        # Display report
        st.success("Soil analysis completed!")

        st.markdown("---")
        st.markdown("## 📋 Soil Analysis Report")

        st.write("**Farmer Name:**", farmer)
        st.write("**Village:**", village)

        st.markdown("### Soil Parameters")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Soil pH", ph)
            st.metric("Nitrogen (N)", nitrogen)

        with col2:
            st.metric("Phosphorus (P)", phosphorus)
            st.metric("Potassium (K)", potassium)

        st.markdown("---")

        st.markdown("### 🌾 Recommended Crops")
        st.success(crop)

        st.markdown("### Suggestions")

        st.write("""
        - Use organic fertilizer when appropriate.
        - Maintain proper irrigation.
        - Base fertilizer application on a soil test.
        """)

        st.info("Status: Soil analysis completed.")
