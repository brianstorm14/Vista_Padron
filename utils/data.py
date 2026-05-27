import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
import base64
import yaml
import re
import unicodedata
import matplotlib.pyplot as plt

from datetime import datetime
from unicodedata import normalize
from utils.connection import connect

def load_queries():
    with open("queries.yaml", "r", encoding="utf-8") as file:
        queries = yaml.safe_load(file)
    return queries

def drop_missing(df):
    df.set_index('tramite_id', inplace=True)
    
    filtered_df = df.loc[df['CURP'].notna()]
    return filtered_df

@st.cache_data
def read_data(user, selection):
    conn = connect()
    queries = load_queries()

    if selection == "complete":
        
        query = queries['complete']
        data = pd.read_sql_query(query, conn)

        columnas_hogar = ["tramite_id",
            "proceso_id",
            "fecha_levantamiento",
            "nombres AS evaluador",
            "noemplado",
            "municipio",
            "localidades",
            "clave_ageb",
            "clave_manzana",
            "lote",
            "folio_id_geo",
            "residente",
            "mayor_edad",
            "conoce_integrantes",
            "informante_alcohol",
            "espacio_realiza_cuestionario",
            "otro_lugar",
            "nombre_informante",
            "telefono_informante",
            "telefo_otro_contacto",
            "correo_electronico_informantefam",
            "cuestionario_se_aplico",
            "nombre_otro_contacto",
            "udshabitaen",
            "asintamiento_irregular",
            "domicilio_geografico",
            "tipo_carretera",
            "derecho_transito",
            "codigo_numero_carretera",
            "termino_camino",
            "tramo_origen_c",
            "tramo_destino_c",
            "margen_domicilio",
            "cadenamiento_kilometro",
            "cadenamiento_metros",
            "tipo_vialidad",
            "registre_el_nombre_de_vialidad_a",
            "num_exterior",
            "num_interior",
            "letra",
            "num_exterior_anterior",
            "codigo_postal",
            "registre_el_tipo_de_asentamiento",
            "nombre_asentamiento",
            "nombre_asentamiento_texto",
            "tipo_vialidad_1",
            "nombre_vialidad_1",
            "tipo_vialidad_2",
            "nombre_vialidad_2",
            "v_posterior_tipo",
            "v_posterior_nombre",
            "descripcion_ubicacion",
            "latitud",
            "longitud",
            "cuantas_personas",
            "comparten_gasto",
            "hogares_grupos",
            "cuantas_viven",
            "tipo_vivienda",
            "tipo_paredes",
            "tipo_techo",
            "tipo_piso",
            "tipo_agua",
            "tiene_cisterna",
            "cant_cuartos",
            "tiene_cuarto_cocina",
            "cuartos_contando_cocina",
            "duermen_en_cocina",
            "tipo_escusado",
            "comparten_servicio_sanitario",
            "tipo_servicio_sanitario",
            "tipo_drenaje",
            "tipo_luz",
            "frecuencia_cortes_energia_electr",
            "focos_incandescentes",
            "focos_ahorradores",
            "combustible",
            "estufa_chimenea",
            "basura",
            "tenencia",
            "monto_mensual",
            "escritura",
            "cuenta_telefono",
            "funciona_telefono",
            "cuantas_lineas_telefonicas",
            "cuenta_celular",
            "funciona_celular",
            "cuantos_celulares",
            "cuenta_tele_paga",
            "funciona_tele_paga",
            "cuantas_televisiones_paga",
            "cuenta_internet",
            "funciona_internet",
            "cuantos_modem",
            "cuenta_automovil",
            "cuenta_van",
            "cuenta_camioneta",
            "cuenta_motocicleta",
            "cuenta_bicicleta",
            "cuenta_triciclo",
            "cuenta_traccion_animal",
            "cuenta_otro_vehiculo",
            "otro_vehiculo",
            "cuenta_radio",
            "funciona_radio",
            "cuantos_radios",
            "cuenta_tele_analogo",
            "funciona_tele_analogo",
            "cuantos_tele_analogo",
            "cuenta_tdigital",
            "funciona_tdigital",
            "cuantos_tdigitales",
            "cuenta_alavado",
            "funciona_alavado",
            "cuantos_alavado",
            "cuenta_aacondicionado",
            "funciona_aacondicionado",
            "cuantos_aacondicionado",
            "cuenta_licuadora",
            "funciona_licuadora",
            "cuantas_licuadoras",
            "cuenta_horno",
            "funciona_horno",
            "cuantos_hornos",
            "cuenta_refrigerador",
            "funciona_refrigerador",
            "cuantos_refrigeradores",
            "cuenta_estufa",
            "funciona_estufa",
            "cuantas_estufas",
            "cuenta_lavadora",
            "funciona_lavadora",
            "cuantas_lavadoras",
            "cuenta_plancha",
            "funciona_plancha",
            "cuantas_planchas",
            "cuenta_mcoser",
            "funciona_mcoser",
            "cuantas_mcoser",
            "cuenta_ventilador",
            "funciona_ventilador",
            "cuantos_ventiladores",
            "cuenta_computadora",
            "funciona_computadora",
            "cuantas_computadoras",
            "cuenta_impresora",
            "funciona_impresora",
            "cuantas_impresoras",
            "cuenta_videojuegos",
            "funcionan_videojuegos",
            "cuantos_videojuegos",
            "cuenta_calentadorsolar",
            "funciona_calentadosolar",
            "cuantos_calentadorsolar",
            "cuenta_calentadorgas",
            "funciona_calentadorgas",
            "cuantos_calentadorgas",
            "creditos",
            "recibe_remesas",
            "recibe_apoyos",
            "otros_apoyos",
            "especifique_apoyos",
            "cuenta_ahorro",
            "credito",
            "otro_credito",
            "hacer_comidas",
            "frutas",
            "verduras",
            "carne",
            "pescado",
            "huevo",
            "cereales",
            "lacteos",
            "leguminosas",
            "azucares",
            "grasas",
            "tuberculos",
            "condimentos",
            "sin_comida",
            "poca_variedad",
            "dejo_comer",
            "comer_menos",
            "sentir_hambre",
            "comer_unavez",
            "hogar_personas_menores",
            "menor_poca_comida",
            "menor_comio_menos",
            "menor_dismuir_comida",
            "menor_sintio_hambre",
            "menor_acosto_hambre",
            "menor_no_comio",
            "gasta_alimentos",
            "frecuencia_alimentos",
            "gasta_transporte",
            "frecuencia_transporte",
            "gasta_agua",
            "frecuencia_agua",
            "gasta_luz",
            "frecuencia_luz",
            "gasta_gas",
            "frecuencia_gas",
            "gasta_telefono",
            "frecuencia_telefono",
            "gasta_salud",
            "frecuencia_salud",
            "gasta_educacion",
            "frecuencia_educacion",
            "gasta_ocio",
            "frecuencia_ocio",
            "gasta_otro",
            "gasto_otrop",
            "gasto_otrop_cantidad",
            "frecuencia_otro_gasto",
            "pedir_sueldo",
            "pedir_cuidado",
            "pedir_trabajo",
            "pedir_acomponar",
            "cuidar_ninos",
            "pedir_cooperacion",
            "privada_por_autoridad",
            "quien_privada",
            "hijo_privlibertad",
            "agua_preocupo",
            "agua_presion",
            "agua_lavarropa",
            "agua_cambiadohorario",
            "agua_cocinar",
            "agua_lavarsemanos",
            "agua_lavarcuerpo",
            "agua_beber",
            "agua_enojo",
            "agua_dormirsed",
            "agua_potable",
            "agua_avergonzado",
            "situacion_hogar",
            "ingreso",
            "linea_pobreza",
            "estoy_acuerdo",
            "geolocalizacion",
            "firma",
            "obs"]
        columnas_personas = ["tramite_id",
            "proceso_id",
            "persona_id",
            "fecha_levantamiento",
            "evaluador",
            "noemplado",
            "municipio",
            "localidades",
            "clave_ageb",
            "clave_manzana",
            "lote",
            "folio_id_geo",
            "CURP",
            "nombres",
            "ap_paterno",
            "ap_materno",
            "esta_registradoa",
            "fecha_nacimiento",
            "estado_nacimiento",
            "pais_origen",
            "estado_menos5",
            "motivo_migro",
            "victimas_delito",
            "hijo_fuera",
            "donde_vivem",
            "vive",
            "parentescop",
            "sexo",
            "sexoreg",
            "cuantos_aos_calculados",
            "acepta_visita",
            "pertenencia_indigenap",
            "comunidad_pertenecep",
            "mayor3",
            "habla_indigena",
            "habla_espaol",
            "sabe_leer",
            "asiste_escuela",
            "dejo_estudio",
            "otro_dejoestudio",
            "donde_escolar",
            "retomar_estudio",
            "nivel_escolar",
            "anio_escolar",
            "tipo_escuela",
            "tiene_beca",
            "quien_otorga_beca",
            "quien_otorga_becae",
            "nivel_aprobado",
            "anio_aprobado",
            "estudios_previos",
            "tiempo_estado_anio",
            "tiempo_estado_mes",
            "situacion_conyugal",
            "trabajo",
            "dedico_tiempo",
            "razon_ausente",
            "razon_ausente_especi",
            "realizo_mes_p",
            "actividad_mesp",
            "desempeo_mesp",
            "clasifique_desempeo",
            "horas_trabajo",
            "cuenta_contrato",
            "tipo_contrato",
            "tuvo_jefe",
            "negocio_propio",
            "actividad_independiente",
            "procesamiento_alimentos_sub",
            "elaboracion_bebidas_tipo",
            "compraventa_tipo",
            "servicios_tipo",
            "tipo_pago",
            "ingresos_propios",
            "frecuencia_ingreso",
            "cuantos_trabajos",
            "prestaciones",
            "goce_sueldo",
            "sar_afore",
            "fondos_pensiones",
            "pension_interna",
            "pension_externa",
            "ingresos_ajenos",
            "tiene_sar",
            "tiene_gastos_medicos",
            "tiene_seguro_vida",
            "tiene_seguro_invalidez",
            "tiene_otro_seguro",
            "recibeApoyo",
            "becaoprog1",
            "becaoprog2",
            "becaoprog3",
            "becaoprog4",
            "becaoprog5",
            "becaoprog6",
            "becaoprog7",
            "becaoprog8",
            "becaoprog9",
            "becaoprog10",
            "becaoprog11",
            "becaoprog12",
            "becaoprog13",
            "becaoprog14",
            "becaoprog15",
            "becaoprog16",
            "becaoprog17",
            "cuanto_mensual",
            "dada_su_condicion",
            "dificultad_ver",
            "causa_ver",
            "certificado_ver",
            "dificultad_escuchar",
            "causa_escuchar",
            "certificado_escuchar",
            "dificultad_hablar",
            "causa_hablar",
            "certificado_hablar",
            "dificultad_caminar",
            "causa_caminar",
            "certificado_caminar",
            "dificultad_brazosm",
            "causa_brazosm",
            "certificado_brazosm",
            "dificultad_intelectual",
            "causa_intelectual",
            "certificado_intelectual",
            "dificultad_psicosocial",
            "causa_psicosocial",
            "certificado_psicosocial",
            "recibe_cuidados",
            "edad_discapacidad",
            "aparato_requiere",
            "talla_de_muleta",
            "cuidador",
            "aquien_cuida",
            "grado_amputacion",
            "tipo_amputacion",
            "afiliado_inscrito",
            "inscrito_insabi",
            "inscrito_imss",
            "inscrito_issste",
            "inscrito_isssteleon",
            "inscrito_pemex_defensa_marina",
            "inscrito_cuidar_salud",
            "inscrito_prestacion",
            "inscrito_jubilacion",
            "inscrito_familiar",
            "inscrito_muerte",
            "inscrito_estudiante",
            "inscrito_contratacion",
            "inscrito_familiar_otro",
            "ha_enfermado",
            "recibio_atencionm",
            "donde_atendio",
            "no_atendio",
            "no_atendio_especifi",
            "puede_gestar",
            "esta_embarazada",
            "semanas_embarazo",
            "seguimiento_embarazo",
            "en_institucion",
            "especificar_67",
            "nin_g",
            "jov_g",
            "muj_g",
            "adu_g",
            "dis_g",
            "mig_g",
            "gay_g",
            "tra_g",
            "int_g",
            "vih_g",
            "afr_g",
            "ind_g",
            "sit_g",
            "nin_disc",
            "jov_disc",
            "muj_disc",
            "adu_disc",
            "dis_disc",
            "mig_disc",
            "gay_disc",
            "tra_disc",
            "int_disc",
            "vih_disc",
            "afr_disc",
            "ind_disc",
            "sit_disc",
            "nin_l_hog",
            "nin_l_esc",
            "nin_l_trab",
            "nin_l_ins",
            "nin_l_esp",
            "nin_l_est",
            "nin_l_via",
            "nin_l_tra",
            "jov_l_hog",
            "jov_l_esc",
            "jov_l_trab",
            "jov_l_ins",
            "jov_l_esp",
            "jov_l_est",
            "jov_l_via",
            "jov_l_tra",
            "adu_l_hog",
            "adu_l_esc",
            "adu_l_trab",
            "adu_l_ins",
            "adu_l_esp",
            "adu_l_est",
            "adu_l_via",
            "adu_l_tra",
            "muj_l_hog",
            "muj_l_esc",
            "muj_l_trab",
            "muj_l_ins",
            "muj_l_esp",
            "muj_l_est",
            "muj_l_via",
            "muj_l_tra",
            "dis_l_hog",
            "dis_l_esc",
            "dis_l_trab",
            "dis_l_ins",
            "dis_l_esp",
            "dis_l_est",
            "dis_l_via",
            "dis_l_tra",
            "mig_l_hog",
            "mig_l_esc",
            "mig_l_trab",
            "mig_l_ins",
            "mig_l_esp",
            "mig_l_est",
            "mig_l_via",
            "mig_l_tra",
            "gay_l_hog",
            "gay_l_esc",
            "gay_l_trab",
            "gay_l_ins",
            "gay_l_esp",
            "gay_l_est",
            "gay_l_via",
            "gay_l_tra",
            "tra_l_hog",
            "tra_l_esc",
            "tra_l_trab",
            "tra_l_ins",
            "tra_l_esp",
            "tra_l_est",
            "tra_l_via",
            "tra_l_tra",
            "int_l_hog",
            "int_l_esc",
            "int_l_trab",
            "int_l_ins",
            "int_l_esp",
            "int_l_est",
            "int_l_via",
            "int_l_tra",
            "vih_l_hog",
            "vih_l_esc",
            "vih_l_trab",
            "vih_l_ins",
            "vih_l_esp",
            "vih_l_est",
            "vih_l_via",
            "vih_l_tra",
            "afr_l_hog",
            "afr_l_esc",
            "afr_l_trab",
            "afr_l_ins",
            "afr_l_esp",
            "afr_l_est",
            "afr_l_via",
            "afr_l_tra",
            "ind_l_hog",
            "ind_l_esc",
            "ind_l_trab",
            "ind_l_ins",
            "ind_l_esp",
            "ind_l_est",
            "ind_l_via",
            "ind_l_tra",
            "sit_l_hog",
            "sit_l_esc",
            "sit_l_trab",
            "sit_l_ins",
            "sit_l_esp",
            "sit_l_est",
            "sit_l_via",
            "sit_l_tra"]

    elif selection == "partial":
        query = queries['partial']
        data = pd.read_sql_query(query, conn)
        columnas_hogar = [] 
        columnas_personas = []

    data = data.loc[:, ~data.columns.duplicated()]

    filtered_df = drop_missing(data)

    if user == "usuario" and selection == "partial":
        pass

    return filtered_df, columnas_hogar, columnas_personas

@st.cache_data
def read_data_metrics():
    conn = connect()
    queries = load_queries()

    query = queries['metrics']
    data = pd.read_sql_query(query, conn)
    
    return data

@st.cache_data
def convert_df(df):
    return df.to_csv().encode('utf-8')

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

def download_df(user, query, selection="complete"):
    df, columnas_hogar, columnas_personas = read_data(user, selection = "complete")

    if query == 1:
        df = df[df.columns.intersection(columnas_personas)]
        filename = "Beneficiarios_2025_Personas.csv"
    elif query == 2:
        df = df[df.columns.intersection(columnas_hogar)]
        filename = "Beneficiarios_2025_Hogar.csv"

    df = df.head(500)
    csv = convert_df(df)

    a = download_button(csv, filename)
    components.html(a, height=0)

def quitar_acentos(text):
    text = unicodedata.normalize('NFD', text)
    text = re.sub(
        r"([^n\u0300-\u036f]|n(?!\u0303(?![\u0300-\u036f])))[\u0300-\u036f]+", r"\1", normalize( "NFD", text), 0, re.I)
    text = normalize( 'NFC', text)
    return text

def metrica_sexo(df):
    
    columna_sexo = df['sexo'].astype(str).str.strip().str.upper()
    
    categorias = {
        "👩🏻 Mujeres": ['M', 'F', 'FEMENINO'],
        "👨🏻 Hombres": ['H', 'HOMBRE', 'MASCULINO'],
        "Transgénero Femenino": ['TRANSGENERO FEMENINO'],
        "Transgénero Masculino": ['TRANSGENERO MASCULINO', 'TRANSGENERO H'],
        "Prefiere No Especificar": ['PREFIERE NO ESPECIFICAR'],
        "No Binario": ['NO BINARIO', 'NB'],
        "Intersexual": ['INTERSEXUAL']
    }

    for sexo, valores in categorias.items():
        cantidad = columna_sexo.isin(valores).sum()
        if cantidad > 0 or sexo in ["👩🏻 Mujeres", "👨🏻 Hombres"]:
            st.write(f"{sexo}: {cantidad}")

def metrica_programa(df, top = 4):
    df_validos = df[df['nombre'].notna().copy()]
    df_validos['nombre'] = df_validos['nombre'].astype(str).str.strip()

    cantidad = df_validos['nombre'].value_counts()
    top_programas = cantidad.head(top)
    otros = cantidad.iloc[top:].sum()

    for program, cantidad in top_programas.items():
        st.write(f"🫱🏼‍🫲🏽 {program}: {cantidad}")
    if otros > 0:
        st.write(f"🫱🏼‍🫲🏽 Otros: {otros}")

def metrica_edad(df):
    
    df_edad = df.copy()
    df_edad['fecha_nacimiento'] = pd.to_datetime(df_edad['fecha_nacimiento'], errors='coerce')
    df_edad['anio_nacimiento'] = df_edad['fecha_nacimiento'].dt.year
    current_year = datetime.now().year
    df_edad['edad'] = pd.to_numeric(current_year - df_edad['anio_nacimiento'], errors='coerce')

    rangos = {
        "👶🏼 Primera infancia": (None, 5),
        "🧒🏻 Niñas y niños": (6, 11),
        "👦🏼 Adolescentes": (12, 17),
        "👨🏻 Jóvenes": (18, 29),
        "👨🏼 Adultos": (30, 64),
        "👴🏻 Adultos mayores": (65, None)
    }

    for categoria, (edad_min, edad_max) in rangos.items():
        if edad_min is None:
            cantidad = df_edad['edad'][df_edad['edad'] <= edad_max].count()
        elif edad_max is None:
            cantidad = df_edad['edad'][df_edad['edad'] > edad_min].count()
        else:
            cantidad = df_edad['edad'][(df_edad['edad'] > edad_min) & (df_edad['edad'] <= edad_max)].count()
        st.write(f"{categoria}: {cantidad}")

def metrica_nacimiento(df):
    df_validos = df[df['estado_nacimiento'].notna()].copy()
    df_validos['estado_nacimiento'] = (df_validos['estado_nacimiento'].astype(str).str.strip().str.replace(r'^\d+\.\s*', '', regex=True).str.lower().str.title().apply(quitar_acentos))

    cantidad_nl = df_validos[df_validos['estado_nacimiento'] == 'Nuevo Leon'].shape[0]
    st.markdown(f"<p style='text-align: center;'>📍 Nuevo León: {cantidad_nl}</p>", unsafe_allow_html=True)

    otros_estados_df = df_validos[df_validos['estado_nacimiento'] != 'Nuevo Leon']
    conteo_estados = otros_estados_df['estado_nacimiento'].value_counts().head(7)

    fig, ax = plt.subplots()
    ax.pie(conteo_estados.values, labels=conteo_estados.index, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')

    st.pyplot(fig)