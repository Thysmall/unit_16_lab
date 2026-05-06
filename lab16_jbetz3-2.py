"""
Name: Global Fire Map
Author: Jordan Betz
Description: Creates a map of fires around the world using data from a CSV file
Date: 5/6/2026
"""

from pathlib import Path
import plotly.express as ex
import csv
from datetime import datetime

path = Path('world_fires_1_day.csv')
lines = path.read_text(encoding='utf-8').splitlines()
reader = csv.reader(lines)
headers = next(reader)

lats:list[float] = []
lons:list[float] = []
brights:list[float] = []
dates:list[datetime] = []

for index, fire in enumerate(reader):
    if index >1000:
        break
    try:
        lat:float = float(fire[0])
        lon:float = float(fire[1])
        bright:float = float(fire[2])
        date:datetime = datetime.strptime(fire[5], "%Y-%m-%d")
        
    except ValueError as e:
        print(f"ValueError found: {e}")
    else:
        lats.append(lat)
        lons.append(lon)
        brights.append(bright)
        dates.append(date)
        
        