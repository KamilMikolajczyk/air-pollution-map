from dataclasses import dataclass

from dataclasses import dataclass


@dataclass
class AIRComponents:
    co: float
    no: float
    no2: float
    o3: float
    so2: float
    pm2_5: float
    pm10: float
    nh3: float


@dataclass
class Polution:
    lon:float
    lat:float
    agi:int
    components:AIRComponents




'''
JSON query result based on : http://api.openweathermap.org/data/2.5/air_pollution?lat=50.0647&lon=19.9450&appid={{weather}}
TEST POSTMAN:


    "coord": {
        "lon": 19.945,
        "lat": 50.0647
    },
    "list": [
        {
            "main": {
                "aqi": 2
            },
            "components": {
                "co": 92.86,
                "no": 0.03,
                "no2": 0.35,
                "o3": 87.71,
                "so2": 0.94,
                "pm2_5": 5.47,
                "pm10": 11.01,
                "nh3": 2.08
            },
            "dt": 1779633834
        }
    ]
}

'''
     