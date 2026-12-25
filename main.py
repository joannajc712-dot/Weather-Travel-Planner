import json
from urllib.request import urlopen
from urllib.parse import quote

print("===== Weather-Based Travel Planner =====")

city = input("請輸入想查詢的縣市（英文）：")

# 取得地區經緯度
url = "https://geocoding-api.open-meteo.com/v1/search?name=" + quote(city) + "&count=1&language=en&countryCode=TW&format=json"

response = urlopen(url)
data = json.loads(response.read().decode("utf-8"))

if "results" in data:
    location = data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    print("\n查詢地區：", location["name"])
    print("緯度：", latitude)
    print("經度：", longitude)

    # 取得天氣資訊
    weather_url = (
        "https://api.open-meteo.com/v1/forecast?"
        + "latitude=" + str(latitude)
        + "&longitude=" + str(longitude)
        + "&current=temperature_2m,precipitation,rain,weather_code"
        + "&hourly=precipitation_probability"
        + "&forecast_days=1"
        + "&timezone=Asia%2FTaipei"
    )

    weather_response = urlopen(weather_url)
    weather_data = json.loads(weather_response.read().decode("utf-8"))

    current = weather_data["current"]

    temperature = current["temperature_2m"]
    precipitation = current["precipitation"]

    rain_probability = weather_data["hourly"]["precipitation_probability"][0]

    print("\n===== 天氣資訊 =====")
    print("目前氣溫：", temperature, "°C")
    print("目前降水量：", precipitation, "mm")
    print("降雨機率：", rain_probability, "%")

else:
    print("找不到這個地區，請重新輸入。")
