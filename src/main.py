from sqlalchemy import create_engine
from pathlib import Path

from extract import extract_routes
from transform import transform_routes
from visualize import create_map
from db.connection import engine
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# Cambia usuario, contraseña y dbname por los tuyos
USER = "postgres"
PASSWORD = "postgres123"
HOST = "localhost"
PORT = "5432"
DBNAME = "flights"

def main():
    logging.info("Starting flight analytics pipeline")
    engine = create_engine(f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}")

    logging.info("Extracting routes from database")
    df_raw = extract_routes(engine)
    logging.info(f"Extracted {len(df_raw)} routes")

    logging.info("Transforming routes")
    df_ready = transform_routes(df_raw)

    out_dir = Path("outfile")
    out_dir.mkdir(exist_ok=True)

    logging.info("Creating route map")
    create_map(df_ready, out_dir / "flight_routes_map.html")

    logging.info("Pipeline finished successfully")
if __name__ == "__main__":
    main()
