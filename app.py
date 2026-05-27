import streamlit as st
import pandas as pd

from io import StringIO
from utils.data import read_data, read_data_metrics, download_df, quitar_acentos, metrica_sexo, metrica_programa, metrica_edad, metrica_nacimiento
from utils.authentication import check_password, get_user

col1, col2, col3 = st.columns(3)
col1.image('images/logo_sii_naranja.png')
col2.empty()
col3.image('images/ayudamos.png')

st.markdown("<h1 style='text-align: center;'>Beneficiados 2025</h1>", unsafe_allow_html=True)

if check_password():

    user = get_user()

    filtered_df, _, _ = read_data(user, selection = "partial")    

    st.dataframe(filtered_df)
    
    curp_list = []

    st.markdown("<h2 style='text-align: center;'>Datos Descriptivos del Padrón SII</h2>", unsafe_allow_html=True)
    
    metrics_df = read_data_metrics()

    col1_mt, col2_mt, col3_mt = st.columns(3)

    with col1_mt:

        st.markdown("<h3 style='text-align: center;'>Por Sexo</h3>", unsafe_allow_html=True) 

        metrica_sex = metrica_sexo(metrics_df)
    
    with col2_mt:

        st.markdown("<h3 style='text-align: center;'>Por Programa Social</h3>", unsafe_allow_html=True)

        metrica_program = metrica_programa(metrics_df, 4)

    with col3_mt:
        st.markdown("<h3 style='text-align: center;'>Por Edad</h3>", unsafe_allow_html=True)

        metrica_age = metrica_edad(metrics_df)

    st.markdown("<h3 style='text-align: center;'>Por Estado de Nacimiento</h3>", unsafe_allow_html=True)

    metrica_estado = metrica_nacimiento(metrics_df)

    st.markdown("<h2 style='text-align: center;'>Búsqueda</h2>", unsafe_allow_html=True)
    busqueda = st.radio(label="Seleccione tipo de búsqueda", options=["Individual", "Grupal"])

    if busqueda == "Individual":
        curp_list = [st.text_input(label="Introduzca el curp a buscar")]

    elif busqueda == "Grupal":
        tipo = st.radio(label="Seleccione tipo de entrada", options=["Archivo de texto", "CURP's separados por coma"])

        if tipo == "CURP's separados por coma":
            curps = st.text_input(label="Introduzca los curp a buscar")
            curp_list = curps.split(",")

        elif tipo == "Archivo de texto":
            curps_file = st.file_uploader(label="Suba un archivo de texto con los curps")

            if curps_file is not None:
                stringio = StringIO(curps_file.getvalue().decode("utf-8"))
                string_data = stringio.read()
                curp_list = string_data.split("\n")
                curp_list = [curp.strip() for curp in curp_list]

    if st.button("Buscar"):
        filtered_df = filtered_df.loc[filtered_df['CURP'].isin(curp_list)]
        filtered_df = filtered_df.dropna(how='all', axis=1)
        filtered_df = filtered_df.drop_duplicates(subset="CURP", keep="first")

        st.subheader("Resultados 🔍")
        st.dataframe(filtered_df)

    st.markdown("<h2 style='text-align: center;'>Descarga</h2>", unsafe_allow_html=True)
    with st.form("my_form", clear_on_submit=False):
        col1_dw, col2_d2 = st.columns(2)
        col1_dw = st.form_submit_button("Download dataframe: Personas", on_click=download_df, kwargs={"user": user, "query": 1, "selection" : "complete"})
        col1_dw = st.form_submit_button("Download dataframe: Hogar", on_click=download_df, kwargs={"user": user, "query": 2, "selection" : "complete"})