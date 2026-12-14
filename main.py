import requests
try:
  url =  "https://geocoding-api.open-meteo.com/v1/search"

  city = input("Enter the city you want to view the weather conditions : ")
  params = {"name" : city,
          "count" : 1,
          "language" : 'en',
          "format" : "json"}
  response = requests.get(url,params=params,timeout=15)
  print(response.status_code)
  response.raise_for_status()
  data = response.json()
  results = data["results"]
  if not data.get("results"):
    print("City not found.")
  else:  
    latitude = results[0]["latitude"]
    longitude = results[0]["longitude"]

  url2 = "https://api.open-meteo.com/v1/forecast"
  params = {"latitude" : latitude,
          "longitude" : longitude,
          "current" : [
              "temperature_2m",
              "relative_humidity_2m",
              "apparent_temperature",
              "is_day",
              "precipitation",
              "weather_code",
              "wind_speed_10m"
          ],
          "timezone" : "auto"}
  response = requests.get(url2,params=params)
  data = response.json()
  print(data['current'])

except requests.exceptions.RequestException as e:
  print(e)
except ValueError as e:
  print(e)  
