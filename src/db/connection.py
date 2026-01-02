from sqlalchemy import create_engine

# Cambia usuario, contraseña y dbname por los tuyos
USER = "postgres"
PASSWORD = "postgres123"
HOST = "localhost"
PORT = "5432"
DBNAME = "flights"

# Creamos la conexión
engine = create_engine(f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}")

def test_connection():
    try:
        with engine.connect() as conn:
            result = conn.execute("SELECT 1")
            print("Conexión OK:", result.fetchone())
    except Exception as e:
        print("Error al conectar:", e)
