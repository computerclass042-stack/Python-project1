import streamlit as st

st.title("Currency Converter")

st.write("1 = USD")
st.write("2 = Dinar")
st.write("3 = Dirham")

usd = 90.79
dinar = 296.20
dhiram = 24.71

# Input lene ke liye Streamlit ke functions
choose = st.number_input("Choose currency (1, 2, or 3)", min_value=1, max_value=3, step=1)
amount = st.number_input("Enter amount", min_value=0)

if st.button("Calculate"):
    if choose == 1:
        st.success(f"Result: {amount * usd}")
    elif choose == 2:
        st.success(f"Result: {amount * dinar}")
    elif choose == 3:
        st.success(f"Result: {amount * dhiram}")
