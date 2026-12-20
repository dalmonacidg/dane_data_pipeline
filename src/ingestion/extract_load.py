import os
from dotenv import load_dotenv
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, URL

load_dotenv()

database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"]),
    database=os.environ["DB_NAME"]
)

# Configure the connection to Postgres on your Linux

ENGINE = create_engine(database_url)

def load_ocupados():
    ROOT_DIR = Path(__file__).resolve().parent.parent.parent
    DATA_PATH = ROOT_DIR / "data" / "raw" / "Ocupados.CSV"
    print ("reading DANE dataset (this may take a few saconds)...")

    # Key columns: Period, Month, Department, Labor Income, Activity Branch, Hours worked
    columns_to_keep = [
        'PERIODO',
        'DIRECTORIO',
        'SECUENCIA_P',
        'HOGAR',
        'ORDEN',
        'MES',
        'DPTO',
        'INGLABO',
        'RAMA2D_R4',
        'P6800'
    ]

    # We read with Latin-1 encoding because DANE uses accents and ñ's in the Windows style
    df = pd.read_csv(
        DATA_PATH,
        sep = ';',
        encoding='latin-1',
        usecols = columns_to_keep
    )

    # Basic cleaning of null data in revenue
    df['INGLABO'] = df['INGLABO'].fillna(0)

    df.columns = df.columns.str.lower()

    print(f"📊 Registros cargados en memoria: {len(df)}")
    print("💾 Inyectando datos en PostgreSQL...")

    # Enviamos los datos a Postgres a una tabla llamada 'raw_ocupados'
    df.to_sql('raw_ocupados', ENGINE, if_exists='replace', index=False, chunksize=10000)
    print("✅ ¡Datos cargados con éxito en la tabla 'raw_ocupados'!")

if __name__ == '__main__':
    load_ocupados()


