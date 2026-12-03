
import streamlit as st

# --------------------------------
# BMI CALCULATOR APPLICATION
# --------------------------------

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f8fc;
}
.title {
    text-align: center;
    color: #1565C0;
    font-size: 40px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #555555;
    font-size: 17px;
}
.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #E3F2FD;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown(
    '<p class="title">⚖️ BMI Calculator</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Calculate your Body Mass Index and understand your weight category.</p>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("About BMI")
st.sidebar.write("""
BMI (Body Mass Index) is a screening measure
that uses height and weight to estimate
whether a person's weight falls within
a particular range.
""")

st.sidebar.info(
    "BMI is a screening tool, not a medical diagnosis."
)

# User Input
st.subheader("Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        max_value=300.0,
        value=70.0,
        step=0.5
    )

with col2:
    height = st.number_input(
        "Height (cm)",
        min_value=50.0,
        max_value=250.0,
        value=170.0,
        step=0.5
    )

# Calculate BMI
if st.button("Calculate BMI", use_container_width=True):

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    st.divider()

    st.subheader("Your BMI Result")

    st.markdown(
        f"""
        <div class="result-box">
            <h2>Your BMI</h2>
            <h1 style="color:#1565C0;">{bmi:.2f}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    # BMI Classification
    if bmi < 18.5:
        category = "Underweight"
        color = "blue"
        recommendation = (
            "Consider discussing your weight and nutritional "
            "needs with a healthcare professional."
        )

    elif bmi < 25:
        category = "Normal Weight"
        color = "green"
        recommendation = (
            "Maintain balanced nutrition, regular physical "
            "activity, and healthy lifestyle habits."
        )

    elif bmi < 30:
        category = "Overweight"
        color = "orange"
        recommendation = (
            "Consider balanced eating habits and regular "
            "physical activity. Seek professional guidance "
            "if needed."
        )

    else:
        category = "Obesity"
        color = "red"
        recommendation = (
            "Consider discussing your health and weight "
            "management options with a healthcare professional."
        )

    st.markdown(
        f"### BMI Category: :{color}[{category}]"
    )

    st.info(recommendation)

    # BMI Reference Table
    st.subheader("BMI Classification Reference")

    bmi_data = {
        "Category": [
            "Underweight",
            "Normal Weight",
            "Overweight",
            "Obesity"
        ],
        "BMI Range": [
            "Below 18.5",
            "18.5 – 24.9",
            "25.0 – 29.9",
            "30.0 and above"
        ]
    }

    st.table(bmi_data)

    # BMI Disclaimer
    st.caption(
        "Note: Standard adult BMI categories are intended "
        "for adults aged 20 and above. BMI interpretation "
        "may differ for children, teenagers, pregnant people, "
        "and certain other populations."
    )

# Footer
st.divider()

st.markdown(
    "<center>Developed with Python and Streamlit ❤️</center>",
    unsafe_allow_html=True
)

