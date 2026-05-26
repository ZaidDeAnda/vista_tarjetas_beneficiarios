from sqlalchemy import create_engine
import pandas as pd
import streamlit as st
from utils.config import Config

@st.cache_resource
def connect(secrets):
    DATABASE_CONNECTION = f'mssql://{secrets["USERNAME"]}:{secrets["PASSWORD"]}@{secrets["SERVER"]}/{secrets["DATABASE"]}?driver={secrets["DRIVER"]}'

    engine = create_engine(DATABASE_CONNECTION)
    connection = engine.connect()

    return connection

def read_data_from_sql(table, selection):
    config = Config()

    secrets = config.get_config()[table]

    conn = connect(secrets)

    if selection == "partial":
        limit = " TOP 500"
    else:
        limit = ""
    query = f'''Select{limit} * FROM vw_beneficariotarjetas'''
        
    data = pd.read_sql_query(query, conn)

    return data


