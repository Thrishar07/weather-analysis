
#working with data (analyze n visualize data from api)
#extracting past 7 days weather info
import requests
from datetime import datetime,timedelta
#calcu dates 
today=datetime.now()
week_ago=today-timedelta(days=7)
print(f"today:{today} \n week:{week_ago}")

#format dates for api (yyyy-mm-dd)
start_date=week_ago.strftime("%Y-%m-%d")
end_date=today.strftime("%Y-%m-%d")

#get paris info
lati=48.85 #paris latitude 
longi=2.35 #paris longitude
url=f"https://api.open-meteo.com/v1/forecast?latitude={lati}&longitude={longi}&current_weather=true&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min&timezone=auto"

response=requests.get(url)
data=response.json()
print(data)


#load it into pandas to organize data
import pandas as pd
daily_data=data['daily']
#creating df
df=pd.DataFrame({
  'date':daily_data['time'],
  'max_temp':daily_data['temperature_2m_max'],
  'min_temp':daily_data['temperature_2m_min']
})
#convert date str to datetime 
df['date']=pd.to_datetime(df['date'])
print(df)


#to visualize the data using matplotlib
import matplotlib.pyplot as plt
#to plot
plt.figure(figsize=(10,6))
plt.plot(df['date'],df['max_temp'],marker='o',label='Max Temp')
plt.plot(df['date'],df['min_temp'],marker='o',label='Min Temp')

#to add labels titles
#for deg sym press "ALT+0176"
plt.xlabel('Date')
plt.ylabel('Temperature(°C)')
plt.title('Paris weather report-Past 7 days')
plt.legend()

#rotate x axis label for readability
plt.xticks(rotation=45)
plt.tight_layout()

#save the plot
plt.savefig('Paris_weather_chart.png')
plt.show()


#save to CSV file save for later use 
import os


if not os.path.exists('data'):
    os.makedirs('data')

csv_path = os.path.join('data', 'paris_weather.csv')

df.to_csv(csv_path, index=False)

