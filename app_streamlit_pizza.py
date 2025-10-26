import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Gráfico de Pizza", page_icon="🍕")

st.title("📊 Gráfico de Pizza - Produtos Vendidos")
st.write("Visualize os produtos vendidos em formato de gráfico de pizza.")

# Dados padrão
dic = {
    'Produto': ['Cerveja', 'Fralda', 'Leite', 'Mel'],
    'Quantidade Vendida': [36.0, 3.0, 13.0, 3.0]
}
df = pd.DataFrame(dic)

# Upload opcional de CSV
uploaded = st.file_uploader("📤 Envie um arquivo CSV (com colunas Produto e Quantidade Vendida):", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded)

st.subheader("📋 Dados de entrada")
st.dataframe(df)

tipo_grafico = st.radio("Selecione o tipo de gráfico:", ("Percentual (%)", "Valores Absolutos"))

def grafico_percentual(df):
    fig, ax = plt.subplots()
    ax.pie(df["Quantidade Vendida"], labels=df["Produto"], autopct="%1.1f%%", startangle=90, shadow=True)
    ax.axis("equal")
    st.pyplot(fig)

def grafico_absoluto(df):
    fig, ax = plt.subplots()
    ax.pie(df["Quantidade Vendida"], labels=df["Produto"], autopct=lambda p: f"{p * sum(df['Quantidade Vendida']) / 100:.0f}", startangle=90)
    ax.axis("equal")
    st.pyplot(fig)

if st.button("Gerar Gráfico"):
    if tipo_grafico == "Percentual (%)":
        grafico_percentual(df)
    else:
        grafico_absoluto(df)
