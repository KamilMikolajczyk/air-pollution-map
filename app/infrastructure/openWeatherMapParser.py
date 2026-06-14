from app.application.pollution_parser import IPolutionDataParser
from app.domain.models.pollution import Polution
from app.domain.models.air_components import AIRComponents


'''
{'coord': {'lon': 20.827, 'lat': 50.9467},
'list':
    [{
        'main': {'aqi': 1}, 
        'components': 
    'co': 112.61, 'no': 0.42, 'no2': 2.08, 
    'o3': 58.39, 'so2': 1.57, 'pm2_5': 3.03, 
    'pm10': 3.6, 'nh3': 1.04},
    'dt': 1781425226
    }]
}
'''


class OpenWeatherMapParser(IPolutionDataParser):
    
    def parse(self, raw_data:dict, city:str=None):
        try:
            coord = raw_data["coord"]#ok
            compontents = raw_data["list"][0]["components"]#ok
            agi_value = raw_data["list"][0]["main"]#ok
            date = raw_data["list"][0]['dt']#ok
            com_ob = AIRComponents(**compontents)

            return Polution(
                aqi=agi_value.get("aqi", 0),
                lon=coord.get("lon", 0),
                lat=coord.get("lat", 0),
                raw_timestamp=date,
                ditailsComponents=com_ob,
                city=city
            )
        except  (KeyError, IndexError) as e:
            return Polution(0, 0.0, 0.0, 0, None, None)
        
        
        
        
def test():
    
    single_data_from_request = {'coord': {'lon': 20.827, 'lat': 50.9467},
                                'list': [
                                    {
                                        'main': {'aqi': 1}, 
                                        'components': {'co': 112.61, 'no': 0.42, 'no2': 2.08, 'o3': 58.39, 'so2': 1.57, 'pm2_5': 3.03, 'pm10': 3.6, 'nh3': 1.04}, 
                                        'dt': 1781425226}]}
    
    ob = OpenWeatherMapParser()
    print(ob.parse(single_data_from_request,"TEST_CITY"))
    
if __name__ == "__main__":
    test()