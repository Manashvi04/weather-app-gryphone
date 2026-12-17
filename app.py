import streamlit as st
import requests
from dotenv import load_dotenv
import os
load_dotenv()

st.set_page_config(page_title="Weather App", page_icon="🌥️")

API_KEY = os.getenv('WEATHER_API_KEY')

st.title("Weather App 🌥️")

st.write("Enter the city name and click the button to fetch the Weather Data")

city = st.text_input('Enter the city name:').strip()

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather Data')):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()
        st.success("Weather data fetched successfuly")
        # Fetch the weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']
        
        st.subheader(f'Weather for {name}, {country}')
        
        col1, col2 = st.columns(2)  # used to display data in 4 columns and in tuple
        col3, col4 = st.columns(2)
        #st.metric --> to display statiscal data
        col1.metric('Temperature', f'🌡️{temperature}℃')
        col2.metric('Humidity', f'💦{humidity}%')
        col3.metric('Wind Speed', f'🍃{wind_speed} m/s')
        col4.metric('Weather', f'🌨️{weather}')
    else:
        st.error('Invalid City Name')
    
    
