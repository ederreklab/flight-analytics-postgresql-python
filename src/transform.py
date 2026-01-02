import pandas as pd

DAY_MAP = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

def parse_point(point):
    # '(lon,lat)' -> (lat, lon)
    lon, lat = point.strip("()").split(",")
    return float(lat), float(lon)

def format_days(days):
    return ", ".join(DAY_MAP[d] for d in days)

def transform_routes(df):
    df = df.copy()

    # Separar coordenadas
    df["dep_lat"], df["dep_lon"] = zip(
        *df["dep_coords"].apply(parse_point)
    )

    # Métricas (redondeo simple)
    df["avg_delay_minutes"] = df["avg_delay_minutes"].round(1)

    df["arr_lat"], df["arr_lon"] = zip(
        *df["arr_coords"].apply(parse_point)
    )

    # Tooltip
    df["tooltip"] = (
        "Route: " + df["departure_airport"] + " → " + df["arrival_airport"] +
        "<br>Duration: " + df["duration"].astype(str) +
        "<br>Days: " + df["days_of_week"].apply(format_days) +
        "<br>Flights: " + df["num_flights"].astype(str) +
        "<br>Avg delay (min): " + df["avg_delay_minutes"].fillna(0).astype(str)
)

    return df

