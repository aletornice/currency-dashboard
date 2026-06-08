import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta

st.set_page_config(page_title="Dashboard BTC & Dólar", layout="wide")
st.title("📈 Dashboard: Bitcoin (BTC/USD) e Dólar (USD/BRL)")

# Sidebar - controles
st.sidebar.header("Configurações")
periodo = st.sidebar.selectbox(
    "Período",
    ["7 dias", "30 dias", "90 dias", "1 ano", "5 anos"]
)

# Mapeamento de períodos
period_map = {
    "7 dias": "7d",
    "30 dias": "1mo",
    "90 dias": "3mo",
    "1 ano": "1y",
    "5 anos": "5y"
}

# Baixar dados
@st.cache_data(ttl=300)  # cache de 5 minutos
def pegar_dados(ticker, periodo):
    dados = yf.download(ticker, period=periodo, interval="1h" if periodo in ["7d", "1mo"] else "1d")
    return dados

btc = pegar_dados("BTC-USD", period_map[periodo])
dolar = pegar_dados("USDBRL=X", period_map[periodo])

# Layout em colunas
col1, col2 = st.columns(2)

with col1:
    st.subheader("Bitcoin (BTC/USD)")
    if not btc.empty:
        # Correção aqui ↓
        atual = float(btc['Close'].iloc[-1])          # garante que é float
        variacao = float((btc['Close'].iloc[-1] - btc['Close'].iloc[0]) / btc['Close'].iloc[0] * 100)
        
        st.metric(
            label="Preço Atual",
            value=f"${atual:,.2f}",
            delta=f"{variacao:.2f}%"
        )
        
        fig_btc = go.Figure()
        fig_btc.add_trace(go.Scatter(x=btc.index, y=btc['Close'], mode='lines', name='BTC/USD'))
        fig_btc.update_layout(height=500, template="plotly_dark")
        st.plotly_chart(fig_btc, use_container_width=True)

with col2:
    st.subheader("Dólar Americano (USD/BRL)")
    if not dolar.empty:
        # Correção aqui ↓
        atual_dolar = float(dolar['Close'].iloc[-1])
        variacao_dolar = float((dolar['Close'].iloc[-1] - dolar['Close'].iloc[0]) / dolar['Close'].iloc[0] * 100)
        
        st.metric(
            label="Cotação Atual",
            value=f"R$ {atual_dolar:.4f}",
            delta=f"{variacao_dolar:.2f}%"
        )
        
        fig_dolar = go.Figure()
        fig_dolar.add_trace(go.Scatter(x=dolar.index, y=dolar['Close'], mode='lines', name='USD/BRL', line=dict(color='orange')))
        fig_dolar.update_layout(height=500, template="plotly_dark")
        st.plotly_chart(fig_dolar, use_container_width=True)

# Tabela de comparação
st.subheader("Últimos valores")
ultimos = st.dataframe(
    pd.concat([
        btc['Close'].tail(5).rename("BTC/USD"),
        dolar['Close'].tail(5).rename("USD/BRL")
    ], axis=1),
    use_container_width=True
)