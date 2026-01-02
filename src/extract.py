import pandas as pd
from db.connection import engine

# Query de ejemplo
def extract_routes(engine):
    query = """
    SELECT
        r.departure_airport,
        r.arrival_airport,
        r.duration,
        r.days_of_week,
        a1.coordinates::text AS dep_coords,
        a2.coordinates::text AS arr_coords,
        COUNT(f.flight_id) AS num_flights,
        AVG(
            EXTRACT(EPOCH FROM (f.actual_departure - f.scheduled_departure)) / 60
        ) AS avg_delay_minutes
    FROM routes r
    JOIN airports_data a1
      ON r.departure_airport = a1.airport_code
    JOIN airports_data a2
      ON r.arrival_airport = a2.airport_code
    LEFT JOIN flights f
      ON r.flight_no = f.flight_no
    GROUP BY
        r.departure_airport,
        r.arrival_airport,
        r.duration,
        r.days_of_week,
        a1.coordinates::text,
        a2.coordinates::text
    """
    df = pd.read_sql(query, engine)
    print(df.head())
    return df
    