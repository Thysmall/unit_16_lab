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

def update_data(reader, lats, lons, brights, dates):
    """Updates input lists with data from input reader

    Args:
        reader (reader): Reader containing data from csv file
        lats (list[float]): list storing latitude values from data
        lons (list[float]): list storing longitude values from data
        brights (list[float]): list storing brightness values from data
        dates (list[date]): list storing date values from data
    """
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

def read_csv_data(path:Path):
    """Read data from a csv data file

    Returns:
        reader: reader of csv data set to the data after headers
    """
    lines = path.read_text(encoding='utf-8').splitlines()
    reader = csv.reader(lines)
    next(reader)
    return reader

def create_world_fires_map_website(relative_file_location:str):
    """Create a website displaying a map of fires around the world using an 
    input csv data file

    Args:
        relative_file_location (str): data file location
    """
    path = Path(relative_file_location)
    reader = read_csv_data(path)
    lats:list[float] = []
    lons:list[float] = []
    brights:list[float] = []
    dates:list[date] = []
    update_data(reader, lats, lons, brights, dates)       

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

if __name__ == "__main__":
    create_world_fires_map_website('world_fires_1_day.csv')

