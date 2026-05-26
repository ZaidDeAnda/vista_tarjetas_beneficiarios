import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
import base64


from utils.connection import connect, read_data_from_sql

def drop_missing(df):
    filtered_df = df.loc[df['CURP'].notna()]
    return filtered_df

def read_data(_table,_selection="complete"):
    if _selection=="debug":
        data = pd.read_csv('data-integrator completo.csv')
    else:
        data = read_data_from_sql(_table, _selection)
    filtered_df = drop_missing(data)
    return filtered_df

def download_button(object_to_download, download_filename):
    """
    Generates a link to download the given object_to_download.
    Params:
    ------
    object_to_download:  The object to be downloaded.
    download_filename (str): filename and extension of file. e.g. mydata.csv,
    Returns:
    -------
    (str): the anchor tag to download object_to_download
    """

    try:
        # some strings <-> bytes conversions necessary here
        b64 = base64.b64encode(object_to_download.encode()).decode()

    except AttributeError as e:
        b64 = base64.b64encode(object_to_download).decode()

    dl_link = f"""
    <html>
    <head>
    <title>Start Auto Download file</title>
    <script src="http://code.jquery.com/jquery-3.2.1.min.js"></script>
    <script>
    $('<a href="data:text/csv;base64,{b64}" download="{download_filename}">')[0].click()
    </script>
    </head>
    </html>
    """
    return dl_link


def download_df(table):
    df = read_data(table)
    csv = df.to_csv().encode('utf-8')
    components.html(
        download_button(csv, f"beneficiarios_{table}.csv"),
        height=0,)
