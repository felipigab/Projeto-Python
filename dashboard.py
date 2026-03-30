# dashboard.py

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Dashboard de Vendas", layout="wide")

st.title("📈 Dashboard de Vendas Inteligente")

# =============================
# CARREGAR DADOS
# =============================

df = pd.read_csv("dados.csv")

# Converter data (se existir)
if 'Data' in df.columns:
    df['Data'] = pd.to_datetime(df['Data'])

# =============================
# TRATAMENTO
# =============================

df['Total'] = df['Quantidade'] * df['Preço']

# =============================
# MÉTRICAS
# =============================

st.subheader("📊 Métricas Gerais")

col1, col2, col3 = st.columns(3)

col1.metric("💰 Receita Total", f"R$ {df['Total'].sum():.2f}")
col2.metric("📦 Total de Vendas", int(df['Quantidade'].sum()))
col3.metric("🏷️ Produtos Únicos", df['Produto'].nunique())

# =============================
# TOP 3 PRODUTOS
# =============================

st.subheader("🏆 Top 3 Produtos")

top_produtos = df.groupby('Produto')['Total'].sum().sort_values(ascending=False).head(3)
st.write(top_produtos)

# =============================
# GRÁFICO
# =============================

st.subheader("📉 Vendas por Produto")

vendas = df.groupby('Produto')['Total'].sum()

fig, ax = plt.subplots()
vendas.plot(kind='bar', ax=ax)
st.pyplot(fig)

# =============================
# FILTRO
# =============================

st.sidebar.header("🔎 Filtro")
produto = st.sidebar.selectbox("Escolha um produto", df['Produto'].unique())

st.subheader(f"📌 Dados filtrados: {produto}")
st.write(df[df['Produto'] == produto])

# =============================
# COMO RODAR
# =============================
# pip install pandas matplotlib streamlit
# streamlit run dashboard.py
