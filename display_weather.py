import os
import requests
from datetime import datetime

def get_weather():
    api_key = input("Masukkan API Key OpenWeatherMap Anda: ")
    
    city = "Jakarta"
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        response.raise_for_status() 
        data = response.json()
        
        print("\nWeather Forecast:")
        
        forecasts = {}
        
        for item in data['list']:
            dt = datetime.fromtimestamp(item['dt'])
            date_str = dt.strftime('%a, %d %b %Y') 
            
            if date_str not in forecasts:
                forecasts[date_str] = item['main']['temp']
                
        count = 0
        for date, temp in forecasts.items():
            if count >= 5: 
                break
            print(f"{date}: {temp}°C")
            count += 1
            
    except requests.exceptions.HTTPError as err:
        print(f"Error: {err}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    get_weather()