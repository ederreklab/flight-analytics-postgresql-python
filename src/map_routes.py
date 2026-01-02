import pandas as pd
import folium
from db.connection import engine
import numpy as np
from pathlib import Path

# Leemos vuelos
query = """
SELECT DISTINCT
    r.departure_airport,
    r.arrival_airport,
    r.duration,
    r.days_of_week,
    a1.coordinates::text AS dep_coords,
    a2.coordinates::text AS arr_coords
FROM bookings.routes r
JOIN bookings.airports_data a1
    ON r.departure_airport = a1.airport_code
JOIN bookings.airports_data a2
    ON r.arrival_airport = a2.airport_code;
"""
df_routes = pd.read_sql(query, engine)
print(df_routes.tail())

# Función para separar punto en lat y lon
def parse_point(pt):
    pt = pt.strip("()")  # quita paréntesis
    lon, lat = map(float, pt.split(","))
    return lat, lon

# Aplicar a columnas de salida y llegada
df_routes['dep_lat'], df_routes['dep_lon'] = zip(*df_routes['dep_coords'].apply(parse_point))
df_routes['arr_lat'], df_routes['arr_lon'] = zip(*df_routes['arr_coords'].apply(parse_point))

print(df_routes.head())

DAY_MAP = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

#Preparar texto del tooltip
def format_days(days):
    """
    Convierte [1,2,3] → 'Monday, Tuesday, Wednesday'
    """
    return ", ".join(DAY_MAP.get(day, str(day)) for day in days)

df_routes['tooltip'] = (
    "Route: " + df_routes['departure_airport'] + " → " + df_routes['arrival_airport'] +
    "<br>Duration: " + df_routes['duration'].astype(str) +
    "<br>Days: " + df_routes['days_of_week'].apply(format_days)
)

# Creamos mapa centrado en Morcu
m = folium.Map(location=[37.2615, 55.5914], zoom_start=4)

# Dibujamos rutas
# Centro aproximado del mapa
map_center = [df_routes['dep_lat'].mean(), df_routes['dep_lon'].mean()]
m = folium.Map(location=map_center, zoom_start=4)

# Dibujar rutas
for _, row in df_routes.iterrows():
    folium.PolyLine(
        locations=[
            (row['dep_lat'], row['dep_lon']),
            (row['arr_lat'], row['arr_lon'])
        ],
        color="#1f77b4",
        weight=1.5,
        opacity=0.6,
        tooltip=folium.Tooltip(row['tooltip'], sticky=True)
    ).add_to(m)

airports = set()

for _, row in df_routes.iterrows():
    airports.add((row['departure_airport'], row['dep_lat'], row['dep_lon']))
    airports.add((row['arrival_airport'], row['arr_lat'], row['arr_lon']))

for code, lat, lon in airports:
    folium.CircleMarker(
        location=(lat, lon),
        radius=3,
        color="black",
        fill=True,
        fill_opacity=0.8,
        popup=code
    ).add_to(m)

# Guardar mapa
m.save("flight_routes_map.html")
print("Mapa creado: flight_routes_map.html")
