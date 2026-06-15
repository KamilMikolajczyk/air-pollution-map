from typing import List, Tuple

#creating 5 x 5 position gid based on core lon/lat (25 points)
class MapCoordinatesGenerator:
    
    DEGREE_LAT_2KM: float = 0.018  #2 km w pionie to zawsze ok. 0.018 stopnia
    DEGREE_LON_2KM: float = 0.028  #2 km w poziomie w Polsce (szerokość ok 51'N) to ok. 0.028 stopnia
    DEGREE_LAT_5KM: float = 0.045
    DEGREE_LON_5KM: float = 0.070

    def __init__(self, lon: float, lat: float) -> None:
        

        if lon is None or lat is None:
            raise ValueError(f"[CRITICAL ERROR] Starting coordinates cannot be Empty or Null. Received LON: {lon}, LAT: {lat}")
        
        self.lon_start = lon
        self.lat_start = lat

    def generate_grid_points(self) -> List[Tuple[float, float]]:
        grid_points = []

        start_lon = round(self.lon_start - self.DEGREE_LON_5KM, 4)
        start_lat = round(self.lat_start + self.DEGREE_LAT_5KM, 4)

        for i in range(10):
            for j in range(10):
                
                lon = round(start_lon + (j * self.DEGREE_LON_2KM), 4)
                lat = round(start_lat - (i * self.DEGREE_LAT_2KM), 4)
                
                grid_points.append((lon, lat))           
        return grid_points

def test():
    generator = MapCoordinatesGenerator(19.9450, 50.0647)
    print(generator.generate_grid_points())


if __name__ == "__main__":
    test()
        
