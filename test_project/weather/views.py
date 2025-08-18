from django.shortcuts import render
import requests
from datetime import datetime



def weather(request):

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Kyiv'


    appid= '5fb38ad25d2340902112da22feda221d'
    url = f'https://api.openweathermap.org/data/2.5/weather'
    params = {'q': city, 'appid': appid, 'units': 'metric'}
    r = requests.get(url, params=params)
    res = r.json()
    if r.status_code != 200 or str(res.get('cod')) != '200':
        return render(request, 'weather/weather.html', {
            'error': 'некорректний запис',
        })

    weather_main = res['weather'][0]['main']
    description = res['weather'][0]['description']
    icon = res['weather'][0]['icon']
    temp = res['main']['temp']
    now = datetime.now()
    day = f"{now.strftime('%A')}, {now.day} {now.strftime('%b')} '{now.strftime('%y')}"
    time_str = now.strftime("%H:%M")
    temp_min = res['main']['temp_min']
    temp_max = res['main']['temp_max']
    humidity = res['main']['humidity']
    clouds = res['clouds']['all']
    wind = res['wind']['speed']


    wm = weather_main.lower()
    if wm == 'clear':
        anim_icon = 'sunny'
    elif wm == 'clouds':
        anim_icon = 'cloudy'
    elif wm in ('rain', 'drizzle'):
        if isinstance(clouds, (int, float)) and clouds < 50:
            anim_icon = 'sun-shower'
        else:
            anim_icon = 'rainy'
    elif wm == 'thunderstorm':
        anim_icon = 'thunder-storm'
    elif wm == 'snow':
        anim_icon = 'flurries'
    else:
        anim_icon = 'cloudy'

    return render(request, 'weather/weather.html',
{
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': day,
        'time': time_str,
        'city': city,
        'temp_min': temp_min,
        'temp_max': temp_max,
        'humidity': humidity,
        'clouds': clouds,
        'wind': wind,
        'anim_icon': anim_icon
        }
        )
