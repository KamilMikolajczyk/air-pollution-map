# Air Pollution Map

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

## Create GitHub Repository

On the GitHub "Create a new repository" page use:

- Repository name: `air-pollution-map`
- Description: `Desktop app for visualizing OpenWeatherMap air pollution data with AQI interpolation`
- Visibility: `Public` or `Private`
- Add README: `Off`
- Add .gitignore: `No .gitignore`
- Add license: `No license`

Keep README and `.gitignore` disabled because this project already contains both files locally.

## Push To GitHub

Before pushing, check what Git will include:

```bash
git status
```

Make sure secrets and virtual environments are ignored:

```bash
git check-ignore -v secrect.json .env .venv312
```

Create the first commit:

```bash
git add .
git commit -m "Add air pollution map application"
```

Connect your local project to the empty GitHub repository:

```bash
git branch -M main
git remote add origin https://github.com/KamilMikolajczyk/air-pollution-map.git
git push -u origin main
```

If `origin` already exists, use:

```bash
git remote set-url origin https://github.com/KamilMikolajczyk/air-pollution-map.git
git push -u origin main
```

Repository URL:

```text
https://github.com/KamilMikolajczyk/air-pollution-map.git
```

## Notes

The pollution layer is interpolated from API sample points, so it is an estimated surface, not a direct measurement for every pixel on the map.
