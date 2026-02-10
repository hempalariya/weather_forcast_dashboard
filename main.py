import streamlit as st

st.title("Weather Forecast for the next days")
place = st.text_input("Place")
days = st.slider("Forcast Days", min_value=1, max_value=5,
                 help="Select a number of days")
option = st.selectbox("Select data to view",
                      ("Temprature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")