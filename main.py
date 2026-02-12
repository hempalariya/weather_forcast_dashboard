import streamlit as st
import plotly.express as px


st.title("Weather Forecast for the next days")
place = st.text_input("Place")
days = st.slider("Forcast Days", min_value=1, max_value=5,
                 help="Select a number of days")
option = st.selectbox("Select data to view",
                      ("Temprature", "Sky"))
st.subheader(f"{option} for the next {days} days in {place}")


dates = ["2026-02-10", "2026-02-11", "2026-02-12"]
temperatures=[10, 11, 15]

figure = px.line(x=dates, y=temperatures, labels={"x": "Date", "y": "Temperature (C)"})
st.plotly_chart(figure)
