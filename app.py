import streamlit as st
import requests

API_KEY="9b5138b74207e46520a35766baf29924"
st.title("weather app")

city = st.text_input("Enter City Name")


if st.button("Get Weather"):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={"hyderabad"}&appid={"9b5138b74207e46520a35766baf29924"}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        st.subheader(f"Weather in {city}")
        st.success(f"Temperature: {temp}°C")
        st.success(f"Humidity: {humidity}%")
        st.success(f"Condition: {weather}")

    else:
        st.error("City not found")