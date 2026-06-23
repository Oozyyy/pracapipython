import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")


def get_weather(city: str):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {"q": city, "appid": API_KEY, "units": "metric", "lang": "ru"}

    try:
        response = requests.get(url, params=params, timeout=5)

        if response.status_code == 401:
            print(
                "Ошибка 401: Неверный API-ключ. Проверьте значение API_KEY в файле .env"
            )
            return None
        elif response.status_code == 404:
            print(f"Ошибка 404: Город '{city}' не найден. Проверьте название.")
            return None

        response.raise_for_status()

        data = response.json()


        weather_info = {
            "город": data.get("name"),
            "температура": data["main"].get("temp"),
            "описание": data["weather"][0].get("description"),
            "влажность": data["main"].get("humidity"),
            "ветер": data["wind"].get("speed"),
        }
        return weather_info

    except requests.exceptions.Timeout:
        print("Ошибка: Превышено время ожидания ответа от сервера (таймаут 5 сек).")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Сетевая ошибка или ошибка HTTP: {e}")
        return None


def main():

    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    else:
        city = input("Введите название города для поиска погоды: ").strip()
        if not city:
            city = "Moscow" 

    print(f"Запрашиваем погоду для города: {city}...\n")

    weather = get_weather(city)

    if not weather:
        print("Не удалось получить данные о погоде.")
        return

    print(f"Погода в {weather['город']}:")
    print(f"  - Температура: {weather['температура']}°C")
    print(f"  - Описание: {weather['описание'].capitalize()}")
    print(f"  - Влажность: {weather['влажность']}%")
    print(f"  - Скорость ветра: {weather['ветер']} м/с")


if __name__ == "__main__":
    main()