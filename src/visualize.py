import folium

def create_map(df, output_path):
    center = [df["dep_lat"].mean(), df["dep_lon"].mean()]
    m = folium.Map(location=[37.2615, 55.5914], zoom_start=4)

    for _, row in df.iterrows():
        folium.PolyLine(
            locations=[(row["dep_lat"], row["dep_lon"]),
                       (row["arr_lat"], row["arr_lon"])],
            tooltip=row["tooltip"],
            weight=1.5,
            opacity=0.6
        ).add_to(m)

    airports = {}
    for _, row in df.iterrows():
        airports[row["departure_airport"]] = (row["dep_lat"], row["dep_lon"])
        airports[row["arrival_airport"]] = (row["arr_lat"], row["arr_lon"])

    for code, (lat, lon) in airports.items():
        folium.CircleMarker(
            location=(lat, lon),
            radius=3,
            color="black",
            fill=True,
            fill_opacity=0.8,
            popup=code
        ).add_to(m)

    m.save(output_path)
