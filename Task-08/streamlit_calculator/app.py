import streamlit as st

# stremlet run cmd uv run streamlit run app.py

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Streamlit Calculator",
    layout="centered",
)

# ----------------------------
# CUSTOM DARK THEME CSS
# ----------------------------
st.markdown("""
<style>
    /* Main background */
    .main {
        background-color: #0d0d0d !important;
    }

    /* Global text color */
    html, body, [class*="css"]  {
        color: #ffffff !important;
        background-color: #0d0d0d !important;
    }

    /* Title styling */
    .title {
        font-size: 40px;
        font-weight: 900;
        color: #ffffff;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 25px;
        letter-spacing: 1px;
    }

    /* Calculator box */
    .calculator-box {
        background: #1a1a1a;
        padding: 30px;
        border-radius: 18px;
        box-shadow: 0px 0px 25px rgba(255,255,255,0.05);
    }

    /* Label text */
    label {
        color: #e5e5e5 !important;
        font-size: 16px;
        font-weight: 500;
    }

    /* Input boxes */
    .stNumberInput input {
        background: #111 !important;
        color: #fff !important;
        border-radius: 8px;
        border: 1px solid #333 !important;
    }

    /* Dropdown */
    .stSelectbox div[data-baseweb="select"] {
        background-color: #111 !important;
        color: #fff !important;
        border-radius: 8px;
        border: 1px solid #333 !important;
    }

    /* Button */
    .stButton>button {
        background: #333;
        color: #fff;
        border-radius: 10px;
        border: 1px solid #444;
        padding: 10px;
        width: 100%;
        font-size: 18px;
        font-weight: 600;
    }
    .stButton>button:hover {
        background: #555;
        border-color: #777;
    }

    /* Result box */
    .result-box {
        background: #111;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        color: #00eaff;
        font-size: 24px;
        font-weight: 800;
        margin-top: 20px;
        border: 1px solid #222;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# FUNCTIONS
# ----------------------------
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def calculate(a, b, op):
    ops = {
        "➕ Add": add,
        "➖ Subtract": subtract,
        "✖ Multiply": multiply,
        "➗ Divide": divide,
    }
    return ops[op](a, b)

# ----------------------------
# UI
# ----------------------------
st.markdown("<div class='title'>Streamlit Calculator</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.markdown("<div class='calculator-box'>", unsafe_allow_html=True)

    num1 = st.number_input("First Number", value=0.0, format="%.3f")
    num2 = st.number_input("Second Number", value=0.0, format="%.3f")

    operation = st.selectbox(
        "Select Operation",
        ["➕ Add", "➖ Subtract", "✖ Multiply", "➗ Divide"]
    )

    if st.button("Calculate"):
        try:
            result = calculate(num1, num2, operation)
            st.markdown(f"<div class='result-box'>Result: {result}</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(str(e))

    st.markdown("</div>", unsafe_allow_html=True)
