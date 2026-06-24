import streamlit as st

# Page Settings
st.set_page_config(
    page_title="FoodRescue AI",
    page_icon="🌱",
    layout="wide"
)

# Title
col1, col2 = st.columns([1,3])

with col1:
    st.image("logo.png.jpeg", width=180)

with col2:
    st.markdown("""
    # FoodRescue AI
    ### Giving Surplus Food to Those in Need
    """)

st.divider()

# Area Selection
location = st.selectbox(
    "📍 Select Area",
    ["Adyar", "Velachery", "Tambaram", "Anna Nagar"]
)

# Food Demand Prediction
guests = st.number_input(
    "👥 Expected Guests",
    min_value=1,
    value=500
)

predicted_meals = int(guests * 0.95)

st.success(
    f"✅ Recommended Meals: {predicted_meals}"
)

# Surplus Calculator
prepared = st.number_input(
    "🍱 Meals Prepared",
    min_value=0,
    value=500
)

served = st.number_input(
    "🍽 Meals Served",
    min_value=0,
    value=420
)

surplus = prepared - served

st.info(
    f"🍲 Surplus Food Available: {surplus} meals"
)

# NGO Recommendation
st.header("🏠 Closest NGO Recommendation")

if location == "Adyar":
    ngo = "Helping Hands"
    distance = "2.3 km"
    contact = "+91 9876543210"

elif location == "Velachery":
    ngo = "Food Bank Chennai"
    distance = "3.1 km"
    contact = "+91 9345678901"

elif location == "Tambaram":
    ngo = "Community Kitchen"
    distance = "4.5 km"
    contact = "+91 9567890123"

else:
    ngo = "Hope Shelter"
    distance = "2.8 km"
    contact = "+91 9123456780"

col1, col2 = st.columns(2)

with col1:
    st.success(f"🏠 NGO: {ngo}")
    st.write(f"📍 Distance: {distance}")
    st.write(f"📞 Contact: {contact}")

with col2:
    st.metric(
        label="People Who Can Be Fed",
        value=surplus
    )

# Impact Analysis
st.header("📊 Impact Analysis")

st.success(
    f"{surplus} people can be fed today!"
)

st.write(
    "Food waste reduced and surplus food redistributed responsibly."
)

st.divider()

st.markdown("""
### 🌍 SDG Impact
- SDG 2: Zero Hunger
- SDG 12: Responsible Consumption and Production

### ⭐ FoodRescue AI helps connect food donors with NGOs and reduces food waste.
""")