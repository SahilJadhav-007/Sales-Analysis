import pandas as pd
import numpy as np
from sqlalchemy import create_engine, text
import logging
import time
from sqlalchemy.engine import URL
from ingestion_db import ingest_db
from getpass import getpass
import os

os.makedirs('logs', exist_ok=True)

logging.basicConfig(
    filename='logs/get_vendor_summary.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='a'
)

def create_vendor_summary(conn):
    """
    This function combines data from the purchases, purchase_prices,
    sales, and vendor_invoice tables using SQL CTEs and JOINs.

    It generates an overall vendor summary containing purchase details,
    sales information, and freight costs, and returns the result
    as a Pandas DataFrame.
    """

    start = time.time()

    vendor_sales_summary = pd.read_sql_query(
        """
        WITH FREIGHT_SUMMARY AS (
            SELECT
                VENDORNUMBER,
                SUM(FREIGHT) AS FREIGHTCOST
            FROM VENDOR_INVOICE
            GROUP BY VENDORNUMBER
        ),

        PURCHASE_SUMMARY AS (
            SELECT
                P.VENDORNUMBER,
                P.VENDORNAME,
                P.DESCRIPTION,
                P.BRAND,
                P.PURCHASEPRICE,
                PP.PRICE AS ACTUAL_PRICE,
                PP.VOLUME,
                SUM(P.QUANTITY) AS TOTAL_PURCHASE_QUANTITY,
                SUM(P.DOLLARS) AS TOTAL_PURCHASE_DOLLARS
            FROM PURCHASES P
            JOIN PURCHASE_PRICES PP
                ON P.BRAND = PP.BRAND
            WHERE P.PURCHASEPRICE > 0
            GROUP BY
                P.VENDORNUMBER,
                P.VENDORNAME,
                P.BRAND,
                P.DESCRIPTION,
                P.PURCHASEPRICE,
                PP.PRICE,
                PP.VOLUME
        ),

        SALES_SUMMARY AS (
            SELECT
                VENDORNO,
                BRAND,
                SUM(SALESQUANTITY) AS TOTAL_SALES_QUANTITY,
                SUM(SALESDOLLARS) AS TOTAL_SALES_DOLLARS,
                SUM(SALESPRICE) AS TOTAL_SALES_PRICE,
                SUM(EXCISETAX) AS TOTAL_EXCISE_TAX
            FROM SALES
            GROUP BY VENDORNO, BRAND
        )

        SELECT
            PS.VENDORNUMBER,
            PS.VENDORNAME,
            PS.BRAND,
            PS.DESCRIPTION,
            PS.PURCHASEPRICE,
            PS.ACTUAL_PRICE,
            PS.VOLUME,
            PS.TOTAL_PURCHASE_QUANTITY,
            PS.TOTAL_PURCHASE_DOLLARS,
            SS.TOTAL_SALES_QUANTITY,
            SS.TOTAL_SALES_DOLLARS,
            SS.TOTAL_SALES_PRICE,
            SS.TOTAL_EXCISE_TAX,
            FS.FREIGHTCOST

        FROM PURCHASE_SUMMARY PS
        LEFT JOIN SALES_SUMMARY SS
            ON PS.VENDORNUMBER = SS.VENDORNO
            AND PS.BRAND = SS.BRAND
        LEFT JOIN FREIGHT_SUMMARY FS
            ON PS.VENDORNUMBER = FS.VENDORNUMBER
        ORDER BY PS.TOTAL_PURCHASE_DOLLARS DESC
        """,
        con=conn
    )

    end = time.time()

    print(f"Time taken: {end - start:.2f} seconds")

    logging.info("Vendor summary created successfully")

    return vendor_sales_summary

def clean_data(df):
    """
    Cleans the vendor sales summary DataFrame by correcting
    data types, handling missing values, removing unwanted
    whitespace, and creating analytical features.
    """

    # 1. Convert VOLUME to float
    df['VOLUME'] = df['VOLUME'].astype('float64')

    # 2. Handle missing values
    # Review missing values before replacing them with zero.
    # Do not blindly replace all missing values.

    # 3. Remove unwanted whitespace
    df['VENDORNAME'] = df['VENDORNAME'].str.strip()
    df['DESCRIPTION'] = df['DESCRIPTION'].str.strip()

    # 4. Calculate gross profit
    df['GROSS_PROFIT'] = (
    df['TOTAL_SALES_DOLLARS'] - df['TOTAL_PURCHASE_DOLLARS']
    )

    # 5. Calculate profit margin safely
    df['PROFIT_MARGIN'] = np.where(
        df['TOTAL_SALES_DOLLARS'] != 0,
        (df['GROSS_PROFIT'] /
         df['TOTAL_SALES_DOLLARS']) * 100,
        np.nan
    )

    # 6. Calculate stock turnover safely
    df['STOCK_TURNOVER'] = np.where(
        df['TOTAL_PURCHASE_QUANTITY'] != 0,
        df['TOTAL_SALES_QUANTITY'] /
        df['TOTAL_PURCHASE_QUANTITY'],
        np.nan
    )

    # 7. Calculate sales-to-purchase ratio safely
    df['SALES_TO_PURCHASE_RATIO'] = np.where(
        df['TOTAL_PURCHASE_DOLLARS'] != 0,
        df['TOTAL_SALES_DOLLARS'] /
        df['TOTAL_PURCHASE_DOLLARS'],
        np.nan
    )

    return df


    

if __name__ == '__main__':

    # Establish MySQL database connection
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
    conn = engine.connect()

    try:
        # Step 1: Create vendor summary
        logging.info("Creating Vendor Summary...")
        summary_df = create_vendor_summary(conn)

        # Step 2: Clean the data
        logging.info("Cleaning Data...")
        clean_df = clean_data(summary_df)

        # Step 3: Validate data
        numeric_cols = clean_df.select_dtypes(include=np.number)

        if np.isinf(numeric_cols).any().any():
            raise ValueError("Infinite values detected!")

        if clean_df.duplicated(
            subset=['VENDORNUMBER', 'BRAND']
        ).any():
            raise ValueError("Duplicate Vendor-Brand combinations found!")

        if clean_df[['VENDORNUMBER', 'BRAND']].isna().any().any():
            raise ValueError("NULL values found in primary key columns!")

        # Step 4: Refresh the summary table
        logging.info("Inserting Data...")

        conn.execute(text("DELETE FROM vendor_sales_summary"))

        ingest_db(
            clean_df,
            'vendor_sales_summary',
            conn,
            if_exists='append'
        )

        # Step 5: Commit transaction
        conn.commit()

        logging.info("Completed successfully")
        print("Vendor summary successfully refreshed!")

    except Exception as e:
        conn.rollback()
        logging.exception(f"Error occurred: {e}")
        raise

    finally:
        conn.close()
        engine.dispose()