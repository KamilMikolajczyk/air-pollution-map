import os
import sys
from pathlib import Path
from typing import Dict, List, Optional
import json

import PySide6

QT_PLUGINS_PATH = Path(PySide6.__file__).resolve().parent / "Qt" / "plugins"
QT_PLATFORMS_PATH = QT_PLUGINS_PATH / "platforms"

os.environ.setdefault("QT_PLUGIN_PATH", str(QT_PLUGINS_PATH))
os.environ.setdefault("QT_QPA_PLATFORM_PLUGIN_PATH", str(QT_PLATFORMS_PATH))

import folium
import numpy as np
from folium.raster_layers import ImageOverlay
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QListWidget,
    QMainWindow, QPushButton, QVBoxLayout, QWidget,
)

from app.domain.models.pollution import Pollution
from app.domain.models.polutionInterpolation import PollutionInterpolator
from app.domain.services.map_grid_generator import MapCoordinatesGenerator
from app.infrastructure.openWeatherMapParser import OpenWeatherMapParser
from app.infrastructure.open_weather.request_client import RequestGenerator

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CITY_LIST_PATH = PROJECT_ROOT / "data" / "city_list.json"
SECRET_PATH = PROJECT_ROOT / "secrect.json"
OPEN_WEATHER_AIR_POLLUTION_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

DEFAULT_CITIES = {
    "Krakow": {"coords": [50.0647, 19.9450]},
    "Warszawa": {"coords": [52.2297, 21.0122]},
    "Gdansk": {"coords": [54.3520, 18.6466]},
    "Barisal":{"coords": [22.7010, 90.3535]}
}
def loading_json_file(path) ->dict:    
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def load_api_key(path: Path = SECRET_PATH) -> Optional[str]:
    if not path.exists():
        return None
    data = loading_json_file(path)
    return data.get("apiid")

def load_city_list(path: Path = CITY_LIST_PATH) -> Dict[str, dict]:
    if not path.exists() or path.stat().st_size == 0:
        return DEFAULT_CITIES
    
    data = loading_json_file(path)
    
    if not isinstance(data, list):
        return data if isinstance(data, dict) else DEFAULT_CITIES

    cities = {}
    for item in data:
        if isinstance(item, dict) and (name := item.get("name") or item.get("city")):
            coord = item.get("coord") if isinstance(item.get("coord"), dict) else item
            if (lat := coord.get("lat")) is not None and (lon := coord.get("lon")) is not None:
                cities[name] = {"coords": [float(lat), float(lon)]}
                
    return cities or DEFAULT_CITIES


class MyWeatherApplication(QMainWindow):
    def __init__(self, city_list: Dict[str, dict], api_key: Optional[str] = None):
        super().__init__()
        self.city_list = city_list
        self.parser = OpenWeatherMapParser()
        self.interpolator = PollutionInterpolator()
        self.request_client = RequestGenerator(api_key, OPEN_WEATHER_AIR_POLLUTION_URL) if api_key else None

        self.setWindowTitle("My Application Pollution Folium")
        self.resize(1000, 600)

        # UI Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_container = QHBoxLayout(central_widget)

        left_side_layout = QVBoxLayout()
        self.status_label = QLabel("Wybierz miasto i kliknij przycisk." if self.request_client else "Brak API key - tylko siatka punktów.")
        self.left_list = QListWidget()
        self.left_list.addItems(self.city_list.keys())

        check_button = QPushButton("Sprawdź zanieczyszczenie")
        check_button.clicked.connect(self.show_pollution_map)

        left_side_layout.addWidget(QLabel("LISTA MIAST DOSTĘPNYCH"))
        left_side_layout.addWidget(self.left_list)
        left_side_layout.addWidget(check_button)
        left_side_layout.addWidget(self.status_label)

        self.web_view = QWebEngineView()
        main_container.addLayout(left_side_layout, stretch=1)
        main_container.addWidget(self.web_view, stretch=3)

        self.render_map(folium.Map(location=[52.2297, 21.0122], zoom_start=6))

    def show_pollution_map(self):
        if not (selected_item := self.left_list.currentItem()):
            self.status_label.setText("Wybierz miasto z listy.")
            return

        city_name = selected_item.text()
        coords = self.city_list.get(city_name, {}).get("coords")
        
        if not coords or len(coords) < 2:
            self.status_label.setText("Brak poprawnych współrzędnych miasta.")
            return

        lat, lon = float(coords[0]), float(coords[1])
        grid_points = MapCoordinatesGenerator(lon=lon, lat=lat).generate_grid_points()
        
        map_object = folium.Map(location=[lat, lon], zoom_start=11)
        folium.Marker(location=[lat, lon], popup=f"<b>{city_name}</b>", tooltip=city_name).add_to(map_object)

        success_count = 0
        pollution_samples = []
        colors = {1: "green", 2: "lightgreen", 3: "orange", 4: "red", 5: "darkred"}

        for p_lon, p_lat in grid_points:
            sample = None
            if self.request_client:
                try:
                    raw_data = self.request_client.request_get({"lat": p_lat, "lon": p_lon})
                    sample = self.parser.parse(raw_data, city=city_name)
                    pollution_samples.append(sample)
                    success_count += 1
                except Exception as error:
                    self.status_label.setText(f"Błąd API dla punktu ({p_lat}, {p_lon}): {error}")

        self.add_interpolation_layer(map_object, pollution_samples)

        for p_lon, p_lat in grid_points:
            sample = self.find_sample_at_point(pollution_samples, p_lon, p_lat)

            #Budowanie popupu ikoloru
            if sample:
                comp = sample.details_components
                popup_text = f"<b>{city_name}</b><br>AQI: {sample.aqi}<br>PM2.5: {comp.pm2_5}<br>PM10: {comp.pm10}<br>Data: {sample.date_processed}"
                color = colors.get(sample.aqi, "blue")
                tooltip_text = f"{city_name}: AQI {sample.aqi}"
            else:
                popup_text = f"<b>{city_name}</b><br>Lon: {p_lon}<br>Lat: {p_lat}<br>Brak danych"
                color = "blue"
                tooltip_text = "Punkt siatki"

            folium.CircleMarker(
                location=[p_lat, p_lon], radius=4, popup=popup_text, tooltip=tooltip_text,
                color=color, fill=True, fill_color=color, fill_opacity=0.9
            ).add_to(map_object)

        self.render_map(map_object)
        
        #Aktualizacja statusu
        if self.request_client:
            self.status_label.setText(f"Pobrano {success_count}/{len(grid_points)} próbek dla: {city_name}")
        else:
            self.status_label.setText("Brak API key - wyświetlono samą siatkę.")

    def add_interpolation_layer(self, map_object: folium.Map, pollution_samples: List[Pollution]):
        if len(pollution_samples) < 3:
            return

        try:
            grid_lon, grid_lat, interpolated_aqi = self.interpolator.interpolate_to_dense_grid(
                pollution_samples,
                grid_resolution=45,
            )
        except Exception as error:
            self.status_label.setText(f"Nie udało się wykonać interpolacji: {error}")
            return

        image = self.create_aqi_overlay_image(interpolated_aqi)
        bounds = [
            [float(grid_lat.min()), float(grid_lon.min())],
            [float(grid_lat.max()), float(grid_lon.max())],
        ]

        ImageOverlay(
            image=image,
            bounds=bounds,
            opacity=0.42,
            name="Interpolacja AQI",
            interactive=False,
            cross_origin=False,
            zindex=1,
        ).add_to(map_object)

    def create_aqi_overlay_image(self, interpolated_aqi):
        values = np.clip(interpolated_aqi.astype(float), 1.0, 5.0)
        stops = np.linspace(1.0, 5.0, 15)
        colors = np.array([
            [0, 130, 70],
            [20, 155, 80],
            [55, 180, 85],
            [95, 200, 85],
            [140, 215, 70],
            [185, 220, 55],
            [225, 215, 45],
            [245, 190, 40],
            [250, 160, 35],
            [245, 125, 35],
            [235, 90, 45],
            [215, 55, 55],
            [185, 35, 65],
            [150, 20, 70],
            [110, 0, 60],
        ])

        rgba = np.zeros((*values.shape, 4), dtype=np.uint8)
        for channel in range(3):
            rgba[:, :, channel] = np.interp(values, stops, colors[:, channel]).astype(np.uint8)

        rgba[:, :, 3] = 130
        return np.flipud(rgba)

    def find_sample_at_point(
        self,
        pollution_samples: List[Pollution],
        lon: float,
        lat: float,
    ) -> Optional[Pollution]:
        for sample in pollution_samples:
            if round(sample.lon, 4) == round(lon, 4) and round(sample.lat, 4) == round(lat, 4):
                return sample
        return None

    def render_map(self, map_object: folium.Map):
        self.web_view.setHtml(map_object.get_root().render())

if __name__ == "__main__":
    qt_app = QApplication(sys.argv)
    window = MyWeatherApplication(load_city_list(), load_api_key())
    window.show()
    sys.exit(qt_app.exec())
