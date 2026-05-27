import streamlit as st
import pandas as pd

st.title("Detector de anomalías contables")
st.write("Prototipo funcional para auditoría contable con IA")

archivo = st.file_uploader(
    "Cargar archivo Excel",
    type=["xlsx"]
)

if archivo is not None:

    df = pd.read_excel(archivo)

    st.subheader("Base de datos cargada")
    st.dataframe(df)

    promedio = df["Monto"].mean()
    desvio = df["Monto"].std()

    limite = promedio + 2 * desvio

    df["Estado"] = df["Monto"].apply(
        lambda x: "Anomalía"
        if x > limite
        else "Normal"
    )

    st.subheader("Resultados del análisis")
    st.dataframe(df)

    total_anomalias = (
        df["Estado"] == "Anomalía"
    ).sum()

    st.metric(
        "Cantidad de anomalías detectadas",
        total_anomalias
    )

    st.subheader("Movimientos sospechosos")

    st.dataframe(
        df[df["Estado"] == "Anomalía"]
    )
