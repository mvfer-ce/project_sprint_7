import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Crear el encabezado
st.header('Vehicle Data Explorer')

st.write(
    'This application allows you to explore and visualize data '
    'from used vehicle listings. Through interactive charts, '
    'you can analyze the distribution of vehicle mileage and '
    'the relationship between mileage and vehicle prices.'
)

# Crear un botón en la aplicación Streamlit para construir el histograma
build_histogram = st.checkbox('Build histogram')

# Lógica a ejecutar cuando se hace clic en el botón
if build_histogram:  # si la casilla de verificación está seleccionada
    # Escribir un mensaje en la aplicación
    st.write(
        'Creating a histogram for the Odontometer Column')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    # Añadir un título al gráfico
    fig.update_layout(title_text='Odometer Distribution')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)


# ----------------------------------------------------------------------------------------------------------------------------------------------

# Crear un botón en la aplicación Streamlit para construir el gráfico de dispersión
build_scatter = st.checkbox('Build scatter plot')

# Lógica a ejecutar cuando se hace clic en el botón
if build_scatter:  # si la casilla de verificación está seleccionada
    # Crear un gráfico de plot utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de scatter
    fig = go.Figure(data=[go.Scatter(x=car_data['odometer'],
                    y=car_data['price'], mode='markers')])

    # Añadir un título al gráfico
    fig.update_layout(title_text='Relationship between Odometer and Price')

    # Mostrar el gráfico Plotly
    st.plotly_chart(fig, use_container_width=True)
