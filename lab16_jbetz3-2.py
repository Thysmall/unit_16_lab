"""
Name: Global Fire Map
Author: Jordan Betz
Description: Creates a map of fires around the world using data from a CSV file
Date: 5/6/2026
"""

from pathlib import Path
import plotly.express as ex
import csv
from datetime import date

path = Path('world_fires_1_day.csv')
lines = path.read_text(encoding='utf-8').splitlines()
reader = csv.reader(lines)
headers = next(reader)

lats:list[float] = []
lons:list[float] = []
brights:list[float] = []
dates:list[date] = []

for index, fire in enumerate(reader):
    if index >1000:
        break
    try:
        lat:float = float(fire[0])
        lon:float = float(fire[1])
        bright:float = float(fire[2])
        dat:date = date.strptime(fire[5], "%Y-%m-%d")
        
    except ValueError as e:
        print(f"ValueError found: {e}")
    else:
        lats.append(lat)
        lons.append(lon)
        brights.append(bright)
        dates.append(dat)       

figure = ex.scatter_geo(
    lat=lats,
    lon=lons,
    color_continuous_scale='turbo',
    color=brights,
    projection="natural earth",
    hover_name=dates,
    title="Global Fires Map",
    labels={'color': 'Brightness'},
    
)

figure.write_html("global_fires_map.html")