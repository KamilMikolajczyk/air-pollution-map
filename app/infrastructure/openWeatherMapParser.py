from DOMEN.Model.Extras.IpolutionParser import IPolutionDataParser
from DOMEN.Model.polution import Polution
from DOMEN.Model.componet import AIRComponents


class OpenWeatherMapParser(IPolutionDataParser):
    
    def parse(self, raw_data:dict, city:str=None):
        try:
            coord = raw_data["coord"][0]
            agi_main_data = raw_data["list"][0]["main"]
            compontents = raw_data["list"][0]["components"]
            date = raw_data["list"][0]["dt"]
            com_ob = AIRComponents(**compontents)

            return Polution(
                compontents.get("agi", 0),
                coord.get("lon", 0),
                coord.get("lat", 0),
                date,
                com_ob,
                city
            )
        except  (KeyError, IndexError) as e:
            return Polution(0, 0.0, 0.0, 0, None, None)