import numpy as np


class MapGeneratorCoordination:
    const5km:float = 0.0449 
    const2km:float = 0.018
    def __init__(self, lon:float, lat:float )-> None:
        if (lon is None and lat is None):
            raise ValueError(f"[CRITICAL ERROR 1] : starting coordinates cannot be Empty or Null: LON: {lon} LAT :{ lat}")
        
        self.lon_start:float = lon
        self.lat:float = lat
        
        
    def GeneratorGridPoints(self) -> None:
        self.MapPointsMinimal = []
        #rounding applayed to cut empty-value presision in line with class constants  
        starting_position = (round(self.lon_start - MapGeneratorCoordination.const5km, 4),\
            round(self.lat + MapGeneratorCoordination.const5km,4))
        
        for i in range(5):
            for j in range(5):
                x =  round(starting_position[0]+ (j * MapGeneratorCoordination.const2km),4)
                y =  round(starting_position[1]+ (i * MapGeneratorCoordination.const2km), 4)
                self.MapPointsMinimal.append((x, y))

def test():
    ob = MapGeneratorCoordination(50.0647, 19.9450)
    ob.GeneratorGridPoints()
    print(ob.MapPointsMinimal)
if __name__ == "__main__":
    test()
        