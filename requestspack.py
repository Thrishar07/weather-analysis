#requesting open meteo for weather info and extracting from its api

import requests 
lati=48.85 #paris latitude 
longi=2.35 #paris longitude  to get wheather reports from open meteo
url= f"https://api.open-meteo.com/v1/forecast?latitude={lati}&longitude={longi}&current_weather=true"
response=requests.get(url)
data=response.json()
print(data)
print(type(data))  #it is dic so u can return val using keys
print(data["current_weather"])


#to extract only info tht u actually need using fn
def get_weather(lati,longi):
  response=requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lati}&longitude={longi}&current_weather=true")
  data=response.json()
  return data["current_weather"]["temperature"]

paris_temp=get_weather(48.85,2.35)
london_temp=get_weather(51.50,-0.12)

print(f"paris:{paris_temp} C")
print(f"london:{london_temp} C")


