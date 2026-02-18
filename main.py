import streamlit as st
st.set_page_config(
    page_title="Smart Calculator (Streamlit)",
    page_icon="🧮",
    layout="centered",
)

st.title("🧮 Smart Calculator")
st.caption("Add / Subtract / Multiply / Divide / Exponent — based on your original backend logic (unchanged).")

# Session state for "loop" behavior
if "running" not in st.session_state:
    st.session_state.running = True  # like while True

# Stop control (equivalent to entering 's')
with st.sidebar:
    st.header("Controls")
    stop_clicked = st.button("🛑 Stop", use_container_width=True)
    if stop_clicked:
        # Equivalent of res == 's' -> break
        st.session_state.running = False

if not st.session_state.running:
    st.success("Loop stopped. Refresh the page to start again.")
    st.stop()

st.info("Choose an operator, provide inputs, then click **Calculate**.")
operator = st.selectbox(
    "Please choose from below options:",
    options=["+", "-", "*", "/", "**"],
    format_func=lambda x: {
        "+": "+  (Addition)",
        "-": "-  (Subtraction)",
        "*": "*  (Multiplication)",
        "/": "/  (Division)",
        "**": "** (Exponent)",
    }[x],
)

# Inputs section (UI only; logic remains same)
values_text = None
num1 = None
num2 = None

if operator in ["+", "*"]:
    values_text = st.text_input(
        "Please enter numbers separated by comma:",
        placeholder="Example: 10, 20, 30.5",
    )
else:
    c1, c2 = st.columns(2)
    with c1:
        num1 = st.text_input("Please enter first number:", placeholder="Example: 10")
    with c2:
        num2 = st.text_input("Please enter second number:", placeholder="Example: 2")

calc = st.button("✅ Calculate", type="primary", use_container_width=True)
if calc:
    try:
        if operator == "+":
            values = values_text.split(",")
            result = 0
            for i in values:
                result = result + float(i)
            st.success(f"Result -> {result}")

        elif operator == "-":
            num1_f = float(num1)
            num2_f = float(num2)
            if num1_f > num2_f:
                st.success(f"{num1_f}-{num2_f}={num1_f - num2_f}")
            elif num1_f < num2_f:
                st.success(f"{num2_f}-{num1_f}={num2_f - num1_f}")
            else:
                st.info(f"{num1_f} and {num2_f} are qual and difference would be zero")

        elif operator == "*":
            values = values_text.split(",")
            result = 1
            for i in values:
                result = result * float(i)
            st.success(f"Result -> {result}")

        elif operator == "/":
            num1_f = float(num1)
            num2_f = float(num2)
            if num2_f != 0:
                st.success(f"{num1_f}/{num2_f}={num1_f / num2_f}")
            else:
                st.error("you cannot divide by zero")

        elif operator == "**":
            num1_f = float(num1)
            num2_f = float(num2)
            if num2_f != 0:
                result = num1_f**num2_f
                if int(result) == result:
                    st.success(f"{num1_f}^{num2_f}={int(result)}")
                else:
                    st.success(f"{num1_f}^{num2_f}={float(result)}")
            else:
                st.info("Value is 1")

        else:
            st.warning("Operators not found, try enter from the above given list")

    except Exception:
        st.error("Invalid input. Please enter valid numeric values (comma-separated for + and *).")

st.divider()
st.caption("Tip: For `+` and `*`, don’t leave the input empty. Use commas like `5,10,15`.")