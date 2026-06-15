import numpy as np
from scipy.interpolate import griddata
from typing import List, Tuple, Dict, Any


class PollutionInterpolator:
    
    
    def interpolate_to_dense_grid(
        self, 
        pollution_data_list: List[any], 
        grid_resolution: int = 100):
        
        known_lats = np.array([p.lat for p in pollution_data_list])
        known_lons = np.array([p.lon for p in pollution_data_list])
        known_aqi = np.array([p.aqi for p in pollution_data_list])
        
        min_lat, max_lat = known_lats.min(), known_lats.max()
        min_lon, max_lon = known_lons.min(), known_lons.max()
        
        dense_lats = np.linspace(min_lat, max_lat, grid_resolution)
        dense_lons = np.linspace(min_lon, max_lon, grid_resolution)
        
        grid_lon, grid_lat = np.meshgrid(dense_lons, dense_lats)
        
        interpolated_aqi = griddata(
            points=(known_lons, known_lats),
            values=known_aqi,
            xi=(grid_lon, grid_lat),
            method='linear'
        )
        interpolated_aqi = np.nan_to_num(interpolated_aqi, nan=np.mean(known_aqi))
        return grid_lon, grid_lat, interpolated_aqi
