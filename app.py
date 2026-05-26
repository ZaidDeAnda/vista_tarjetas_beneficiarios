import streamlit as st

from io import StringIO

from utils.data import read_data, download_df
from utils.authentication import check_password

#content
col1, col2 = st.columns(2)
col1.image('c:NL/auxiliar/sii.png',width=300)
col2.write("## **Secretaría de Igualdad e Inclusion**")
st.write('## Registro de Beneficiarios')

if check_password():

    #Este selection controla que datos se van a mostrar. Partial muestra el query solo con las columnas seleccionadas. Complete muestra TODAS las columnas

    st.subheader("Registro de tarjetas Programas sociales")
    try:
        vw_programas = read_data("ps", "partial")
        st.dataframe(vw_programas)
        with st.form("my_form", clear_on_submit=False):
            submit = st.form_submit_button("Descargar BD", on_click=download_df, kwargs={"table" : "ps"})
    except:
        st.warning("Lo sentimos, la base de datos está presentando algunos fallos, estamos trabajando en ello ⚙ 👷‍♂️")

    st.markdown('-----')

    st.subheader("Registro de tarjetas Jefas de Familia")

    try:
        vw_jefas = read_data("jf", "partial")
        st.dataframe(vw_jefas)
        with st.form("my_form2", clear_on_submit=False):
            submit = st.form_submit_button("Descargar BD", on_click=download_df, kwargs={"table" : "jf"})
    except:
        st.warning("Lo sentimos, la base de datos está presentando algunos fallos, estamos trabajando en ello ⚙ 👷‍♂️")



