import streamlit as st
import requests

resp = requests.get("https://api.open-meteo.com/v1/forecast?latitude=43.572815&longitude=43.066803&hourly=temperature_2m,relative_humidity_2m,dew_point_2m,precipitation_probability,precipitation,surface_pressure,pressure_msl,visibility,wind_speed_10m,soil_temperature_0cm&daily=uv_index_max,sunrise,sunset&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation,pressure_msl,surface_pressure")
print(resp)
value = resp.json()

st.sidebar.header("Sidebar")
button = st.sidebar.button("Show Other Details")
if button:
    st.sidebar.write("Latitude:", value["latitude"])
    st.sidebar.write("Longitude:", value["longitude"])
    st.sidebar.write("Elevation:", value["elevation"])

st.audio("Welcome.m4a")
st.header("Weather Dashboard")
st.image("Weather.avif", width=200)
st.image("Flag.jpg", caption="Chengdu, China", width=300)
st.write("Temperature:", value["current"]["temperature_2m"])
st.write("Wind Speed:", value["current"]["wind_speed_10m"])
st.write("Humidity:", value["current"]["relative_humidity_2m"])
st.write("Surface Pressure:", value["current"]["surface_pressure"])
st.video('https://www.youtube.com/watch?v=Sl6DbRoX9X4&pp=ygUSd2VhdGhlciB0aW1lIGxhcHNl')