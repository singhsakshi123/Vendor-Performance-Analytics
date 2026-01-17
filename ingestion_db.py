import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# Make sure logs folder exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine("sqlite:///inventory.db")

def ingest_db(df, table_name, engine):
    df.to_sql(table_name, con=engine, if_exists="replace", index=False)

def load_raw_data():
    start = time.time()

    DATA_DIR = "Data"   # change this to "data" if your folder name is lowercase

    for file in os.listdir(DATA_DIR):
        if file.endswith(".csv"):
            df = pd.read_csv(os.path.join(DATA_DIR, file))
            logging.info(f"Ingesting {file} in db")
            ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info("Ingestion Complete")
    logging.info(f"Total Time Taken: {total_time:.2f} minutes")

if __name__ == "__main__":
    load_raw_data()
