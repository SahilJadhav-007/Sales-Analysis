import os
import time
import logging

import pandas as pd
import numpy as np

from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename = "logs/ingestion_db.log",
    level = logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a",
    force=True
)
logging.info("Logging system initialized")

data_path = 'data'
files = [
    file for file in os.listdir(data_path)
    if file.lower().endswith('.csv')
]
print(files)

# This code is used to load the heading of the data

username = input("Enter MySQL username: ")
password = getpass("Enter MySQL password: ")


connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="inventory_db"
)

engine = create_engine(connection_url)

'''This code gives us on which table are we'''
with engine.connect() as connection:
    result = connection.execute(text("SELECT DATABASE()"))
    print(result.scalar())


def ingest_db(df, table_name, engine, if_exists='replace'):

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists=if_exists,
        index=False,
        chunksize=10000
    )

    logging.info(
        f"Successfully ingested {len(df)} records into {table_name}"
    )

    print(f"Successfully ingested {len(df)} records into {table_name}")




def load_raw_data():

    start = time.time()

    print("Starting data ingestion...")
    logging.info("----------Starting data ingestion----------")

    for file in files:

        file_path = os.path.join(data_path, file)
        table_name = file[:-4]

        try:

            print(f"\nReading {file}...")
            logging.info(f"Reading {file}...")

            first_chunk = True
            total_rows = 0

            # Read each CSV file in chunks
            for chunk in pd.read_csv(file_path, chunksize=100000):

                # First chunk replaces the existing table.
                # Remaining chunks are appended to the same table.
                if_exists = 'replace' if first_chunk else 'append'

                ingest_db(
                    chunk,
                    table_name,
                    engine,
                    if_exists=if_exists
                )

                total_rows += len(chunk)
                first_chunk = False

                print(f"Total records uploaded to {table_name}: {total_rows}")
                logging.info(
                    f"Total records uploaded to {table_name}: {total_rows}"
                )

            if first_chunk:
                print(f"No records found in {file}")
                logging.warning(f"{file} is empty")

            else:
                print(f"{table_name} refreshed successfully!")
                logging.info(f"{table_name} refreshed successfully!")

        except Exception:
            logging.exception(f"Failed to ingest {file}")
            print(f"ERROR: Failed to ingest {file}. Check the log file.")

    end = time.time()

    total_time = (end - start) / 60

    print("\nData ingestion process finished!")
    print(f"Total time taken: {total_time:.2f} minutes")

    logging.info("----------Data ingestion process finished----------")
    logging.info(f"Total time taken: {total_time:.2f} minutes")

if __name__ == '__main__':
    load_raw_data()