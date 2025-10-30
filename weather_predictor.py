from django.shortcuts import render

# Create your views here.

# -------------------------------------------AI/ML----------------------------------------------------
# API - Current Weather & 3-day forecast:

import requests
from datetime import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class WeatherDataPlaceAPI(APIView):
    
    def get(self, request, format=None):
        # Set your API key directly or use environment variables
        api_key = "051e107f9fe941ff82e90520241309"
        # location = input("Enter the city name: ")
        location = request.GET.get('loc')

        # Request 3-day forecast:
        days = 3  
        complete_api_link = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={location}&days={days}&aqi=no"
        api_link = requests.get(complete_api_link)
        api_data = api_link.json()

        # Check if the city was found
        if 'error' in api_data:
            # print(f"Invalid City: {location}, Please check your city name.")
            return Response({"msg":f"Invalid City: {location}, Please check your city name."}, status=status.HTTP_200_OK)
        else:
            # Fetch and store current weather data
            temp_city = api_data['current']['temp_c']  # Temperature is in Celsius
            weather_desc = api_data['current']['condition']['text']
            hmdt = api_data['current']['humidity']
            wind_spd = api_data['current']['wind_kph']
            date_time = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")
            
            # Display the current weather data
            # print("              _")
            # print(f"Weather Status for - {location.upper()} || {date_time}")
            # print("              _")
            # print(f"Current temperature: {temp_city:.2f}°C")
            # print(f"Weather description: {weather_desc}")
            # print(f"Humidity: {hmdt}%")
            # print(f"Wind Speed: {wind_spd} km/h\n")

            current_weather_obj = {
                # "Weather_status" : location.upper(),
                "Date_time" : date_time,
                "Curr_Temp" : temp_city,
                "Weather_Dsc": weather_desc,
                "Humidity" : hmdt,
                "Wind_Speed" : wind_spd
            }
            
            # Fetch and display the weather forecast for the next few days
            # print(f"Forecast for the next {days} days:\n")

            forcast_arr = []
            for forecast_day in api_data['forecast']['forecastday']:
                date = forecast_day['date']
                day_temp = forecast_day['day']['avgtemp_c']  # Average temp for the day
                condition = forecast_day['day']['condition']['text']
                max_temp = forecast_day['day']['maxtemp_c']
                min_temp = forecast_day['day']['mintemp_c']
                chance_of_rain = forecast_day['day']['daily_chance_of_rain']
                
                # print(f"Date: {date}")
                # print(f"Average Temperature: {day_temp}°C")
                # print(f"Max Temperature: {max_temp}°C")
                # print(f"Min Temperature: {min_temp}°C")
                # print(f"Weather Condition: {condition}")
                # print(f"Chance of Rain: {chance_of_rain}%\n")

                forcastobj = {
                    "Date" : date,
                    "Average_Temp" : day_temp,
                    "Max_Temp" : max_temp,
                    "Min_Temp" : min_temp,
                    "Weather_Condition" : condition,
                    "Chances_of_Rain" : chance_of_rain
                }

                forcast_arr.append(forcastobj)

            DataOBJ = {
                "Current_weather_data" : current_weather_obj,
                "Forcast_data" : forcast_arr
            }
            print("dataobj--", DataOBJ)
            return Response(DataOBJ, status=status.HTTP_200_OK)
        

class WeatherDataLatLongAPI(APIView):
    
    def get(self, request, format=None):
        # Set your API key directly or use environment variables
        api_key = "051e107f9fe941ff82e90520241309"
        # location = input("Enter the city name: ")
        latitude = request.GET.get('lat')
        longitude = request.GET.get('long')

        # Set your API key directly or use environment variables
        api_key = "051e107f9fe941ff82e90520241309"

        # Combine latitude and longitude into one query string
        location = f"{latitude},{longitude}"

        # Request 3-day forecast for the given latitude and longitude
        days = 3  # Number of forecast days
        complete_api_link = f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={location}&days={days}&aqi=no"
        api_link = requests.get(complete_api_link)
        api_data = api_link.json()

        # Check if the region was found
        if 'error' in api_data:
            print(f"Invalid Coordinates: {location}, Please check your latitude and longitude.")
            return Response({"msg":f"Invalid Coordinates: {location}, Please check your latitude and longitude."}, status=status.HTTP_200_OK)
        else:
            # Fetch and store current weather data
            temp_city = api_data['current']['temp_c']  # Temperature is in Celsius
            weather_desc = api_data['current']['condition']['text']
            hmdt = api_data['current']['humidity']
            wind_spd = api_data['current']['wind_kph']
            date_time = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")
            
            # Display the current weather data
            # print("              _")
            # print(f"Weather Stats for - {location} || {date_time}")
            # print("              _")
            # print(f"Current temperature: {temp_city:.2f}°C")
            # print(f"Weather description: {weather_desc}")
            # print(f"Humidity: {hmdt}%")
            # print(f"Wind Speed: {wind_spd} km/h\n")

            current_weather_obj = {
                "Weather_status" : location,
                "Date_time" : date_time,
                "Curr_Temp" : temp_city,
                "Weather_Dsc": weather_desc,
                "Humidity" : hmdt,
                "Wind_Speed" : wind_spd
            }
            
            # Fetch and display the weather forecast for the next few days
            # print(f"Forecast for the next {days} days:\n")

            
            
            # Fetch and display the weather forecast for the next few days
            # print(f"Forecast for the next {days} days:\n")
            forcast_arr = []
            for forecast_day in api_data['forecast']['forecastday']:
                date = forecast_day['date']
                day_temp = forecast_day['day']['avgtemp_c']  # Average temp for the day
                condition = forecast_day['day']['condition']['text']
                max_temp = forecast_day['day']['maxtemp_c']
                min_temp = forecast_day['day']['mintemp_c']
                chance_of_rain = forecast_day['day']['daily_chance_of_rain']
                
                # print(f"Date: {date}")
                # print(f"Average Temperature: {day_temp}°C")
                # print(f"Max Temperature: {max_temp}°C")
                # print(f"Min Temperature: {min_temp}°C")
                # print(f"Weather Condition: {condition}")
                # print(f"Chance of Rain: {chance_of_rain}%\n")

                forcastobj = {
                    "Date" : date,
                    "Average_Temp" : day_temp,
                    "Max_Temp" : max_temp,
                    "Min_Temp" : min_temp,
                    "Weather_Condition" : condition,
                    "Chances_of_Rain" : chance_of_rain
                }

                forcast_arr.append(forcastobj)

            DataOBJ = {
                "Current_weather_data" : current_weather_obj,
                "Forcast_data" : forcast_arr
            }
            print("dataobj--", DataOBJ)

            return Response(DataOBJ, status=status.HTTP_200_OK)