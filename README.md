<a name="readme-top"></a>

<br />
<div align="center">
  <a href="https://www.nl.gob.mx/igualdadeinclusion">
    <img src="images/logo_sii_naranja.png" alt="Logo SII" width="120">
  </a>

<h3 align="center">Vista Padron</h3>
  <p align="center">
    Aplicación desarrollada en Streamlit para disponibilizar información del padrón de beneficiados 2025, permitiendo consultar datos descriptivos generales del Padrón de la SII, realizar búsquedas por CURP y descargar información relacionada con personas y hogares.
    <br />
    <a href="#uso"><strong>Ver cómo usar »</strong></a>
    <br />
    <br />
  </p>
</div>

<details>
  <summary>Tabla de contenidos</summary>
  <ol>
    <li>
      <a href="#acerca-del-proyecto">Acerca del proyecto</a>
      <ul>
        <li><a href="#funcionalidades-principales">Funcionalidades principales</a></li>
        <li><a href="#arquitectura">Arquitectura</a></li>
      </ul>
    </li>
    <li>
      <a href="#iniciando">Iniciando</a>
      <ul>
        <li><a href="#prerequisitos">Prerequisitos</a></li>
        <li><a href="#instalación">Instalación</a></li>
        <li><a href="#credenciales">Credenciales</a></li>
      </ul>
    </li>
    <li><a href="#uso">Uso</a></li>
    <li><a href="#estructura-del-repositorio">Estructura del repositorio</a></li>
    <li><a href="#contacto">Contacto</a></li>
  </ol>
</details>

## Acerca del proyecto

Este repositorio contiene una aplicación web desarrollada en **Streamlit** para consultar, visualizar y descargar información relacionada con el padrón de **Beneficiados 2025**.

La plataforma permite disponibilizar información de manera controlada mediante autenticación de usuarios. Una vez dentro, el usuario puede consultar información parcial del padrón, visualizar métricas descriptivas y realizar búsquedas específicas por CURP.

El flujo principal del sistema consiste en cargar una o varias CURP, cruzarlas contra la información disponible del padrón y devolver los registros correspondientes. Además, la aplicación permite descargar información completa en dos niveles:

- **Personas**
- **Hogar**

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

---

### Funcionalidades principales

#### Autenticación de usuarios 🔐

La aplicación cuenta con un sistema de autenticación para controlar el acceso a la información.

Cada usuario puede tener permisos o información filtrada según la lógica definida en el módulo de autenticación y lectura de datos.

---

#### Consulta de padrón 👥

Después de iniciar sesión, la aplicación carga una vista parcial de los datos disponibles para el usuario.

Esta información se muestra en una tabla interactiva dentro de Streamlit.

---

#### Datos descriptivos del padrón 📊

La plataforma incluye una sección de métricas descriptivas generales del padrón SII.

Las métricas disponibles son:

- Distribución por sexo
- Distribución por programa social
- Distribución por edad
- Distribución por estado de nacimiento

Estas métricas permiten obtener una vista rápida sobre la composición del padrón.

---

#### Búsqueda individual por CURP 🔎

Permite consultar información de una persona beneficiaria a partir de una CURP.

El usuario introduce la CURP en un campo de texto y la aplicación filtra el padrón para mostrar únicamente los registros encontrados.

---

#### Búsqueda grupal por CURP 📄

Permite consultar múltiples CURP mediante dos métodos:

1. **CURP's separadas por coma**
   - El usuario introduce varias CURP en un solo campo de texto.
   - La aplicación separa los valores y ejecuta la búsqueda.

2. **Archivo de texto**
   - El usuario carga un archivo `.txt` con una CURP por línea.
   - La aplicación lee el archivo, limpia los espacios y realiza el cruce contra el padrón.

---

#### Descarga de información ⬇️

La plataforma permite descargar información completa desde dos fuentes o consultas principales:

- **Personas**
- **Hogar**

Estas descargas se generan con base en el usuario autenticado y la selección completa de información.

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

---

### Flujo general de operación

1. El usuario ingresa a la plataforma.
2. Se autentica con usuario y contraseña.
3. La aplicación carga la información parcial disponible.
4. Se muestran métricas descriptivas del padrón.
5. El usuario selecciona el tipo de búsqueda:
   - Individual
   - Grupal
6. La aplicación cruza las CURP ingresadas contra el padrón.
7. Se muestran los resultados encontrados.
8. El usuario puede descargar información de:
   - Personas
   - Hogar

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

---

### Arquitectura

- **Streamlit** para la interfaz web
- **Pandas** para procesamiento, cruce y limpieza de datos
- **Python** para la lógica de consulta y autenticación
- Módulos utilitarios en `utils/` para:
  - Lectura de datos
  - Descarga de información
  - Limpieza de texto
  - Métricas descriptivas
  - Autenticación de usuarios

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

## Iniciando

Para poder ejecutar el proyecto en local, sigue estos pasos:

### Prerequisitos

- Python instalado
- Dependencias incluidas en `requirements.txt`
- Acceso a los archivos o fuentes de datos del padrón
- Credenciales de usuario válidas

### Instalación

1. Clonar repositorio:

```bash
git clone https://github.com/brianstorm14/Vista_Padron.git
cd Vista_Padron
```

2. Crear entorno virtual:

```bash
python -m venv venv
```

3. Activar entorno virtual:

Para Windows:
```bash
source venv/Scripts/activate
```

Para Mac/Linux:
```bash
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

### Credenciales
La aplicación utiliza autenticación para controlar el acceso a la información.
Las credenciales y permisos de usuario se administran desde el módulo:
utils/authentication.py
En caso de utilizar variables de entorno, se recomienda manejar usuarios, contraseñas y rutas sensibles mediante un archivo .env.
Ejemplo:
```bash
USER_1=usuario
PASSWORD_1=contraseña
```

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

## Uso
Para levantar la aplicación de Streamlit, ejecuta:

```bash
streamlit run app.py
```

Una vez iniciada la aplicación:
1. Ingresa tus credenciales.
2. Revisa la información parcial del padrón.
3. Consulta los datos descriptivos generales.
4. Selecciona el tipo de búsqueda:
- Individual
- Grupal
5. Ingresa una CURP o carga un archivo con múltiples CURP.
6. Presiona el botón Buscar.
7. Revisa los resultados.
8. Descarga la información de Personas u Hogar si es necesario.

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

## Estructura del repositorio
```text
.
├─ app.py
├─ requirements.txt
├─ images/
│  ├─ logo_sii_naranja.png
│  └─ ayudamos.png
└─ utils/
   ├─ data.py
   └─ authentication.py
```

Nota: La estructura puede variar dependiendo de la ubicación final de los archivos de datos, credenciales o módulos adicionales.

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p>

## Contacto
Brian De Anda - jafeth1114@gmail.com
Project Link: https://github.com/brianstorm14/Vista_Padron.git

<p align="right">(<a href="#readme-top">regresar arriba</a>)</p> ```