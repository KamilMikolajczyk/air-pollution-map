![1781535660186](image/README/1781535660186.png)![1781535663693](image/README/1781535663693.png)![1781535666208](image/README/1781535666208.png)# Air Pollution Map

Desktop application for checking air pollution data from OpenWeatherMap and displaying interpolated AQI values on an interactive map.

## Features

- fetches air pollution data from OpenWeatherMap API
- generates a 5x5 coordinate grid around a selected city
- parses AQI and air components such as PM2.5, PM10, NO2 and O3
- interpolates pollution values between measurement points
- displays a fog-like pollution layer on a Folium map inside a PySide6 GUI

## Project Structure

```text
app/
├── domain/
│   ├── models/
│   └── services/
├── infrastructure/
│   └── open_weather/
presentation/
data/
```

- `app/domain/` - domain models and domain services
- `app/infrastructure/` - OpenWeather API client and parser
- `presentation/` - PySide6 desktop interface
- `data/` - city data

## Requirements

- Python 3.12
- OpenWeatherMap API key

## Installation

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv312
source .venv312/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install PySide6 folium requests numpy scipy Pillow
```

## Configuration

Create a `secrect.json` file in the project root:

```json
{
  "apiid": "YOUR_OPENWEATHER_API_KEY"
}
```

This file is ignored by Git and should not be committed.

## Run

Start the application:

```bash
python -m presentation.app
```

## GitHub

Before pushing, check what Git will include:

```bash
git status
```

Make sure secrets and virtual environments are ignored:

```bash
git check-ignore -v secrect.json .env .venv312
```

Create a commit:

```bash
git add .
git commit -m "Add air pollution map application"
```

Create an empty repository on GitHub, then connect it:

```bash
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

If the remote already exists, use:

```bash
git remote set-url origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

## Notes

The pollution layer is interpolated from API sample points, so it is an estimated surface, not a direct measurement for every pixel on the map.
