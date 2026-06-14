import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(page_title="Dashboard BTC & Dólar", layout="wide")
st.title("📈 Dashboard: Bitcoin (BTC/USD) e Dólar (USD/BRL)")

# Sidebar
st.sidebar.header("Configurações")
periodo = st.sidebar.selectbox(
    "Período", ["7 dias", "30 dias", "90 dias", "1 ano", "5 anos"]
)

period_map = {
    "7 dias": "7d", "30 dias": "1mo", "90 dias": "3mo",
    "1 ano": "1y", "5 anos": "5y"
}

@st.cache_data(ttl=300)
def pegar_dados(ticker, periodo):
    interval = "1h" if periodo in ["7d", "1mo"] else "1d"
    return yf.download(ticker, period=periodo, interval=interval, progress=False)

btc = pegar_dados("BTC-USD", period_map[periodo])
dolar = pegar_dados("USDBRL=X", period_map[periodo])

# ==================== GRÁFICOS ====================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Bitcoin (BTC/USD)")
    if not btc.empty and len(btc) > 1:
        atual = float(btc['Close'].iloc[-1])
        variacao = float((btc['Close'].iloc[-1] - btc['Close'].iloc[0]) / btc['Close'].iloc[0] * 100)
        
        st.metric("Preço Atual", f"${atual:,.2f}", f"{variacao:.2f}%")
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=btc.index, y=btc['Close'], mode='lines', name='BTC/USD', line=dict(color='#00ff00')))
        fig.update_layout(height=500, template="plotly_dark", title="Evolução do Bitcoin")
        st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Dólar Americano (USD/BRL)")
    if not dolar.empty and len(dolar) > 1:
        atual_dolar = float(dolar['Close'].iloc[-1])
        variacao_dolar = float((dolar['Close'].iloc[-1] - dolar['Close'].iloc[0]) / dolar['Close'].iloc[0] * 100)
        
        st.metric("Cotação Atual", f"R$ {atual_dolar:.4f}", f"{variacao_dolar:.2f}%")
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=dolar.index, y=dolar['Close'], mode='lines', name='USD/BRL', line=dict(color='orange')))
        fig.update_layout(height=500, template="plotly_dark", title="Evolução do Dólar")
        st.plotly_chart(fig, use_container_width=True)

# ==================== TABELA SIMPLIFICADA ====================
st.subheader("Últimos 5 fechamentos")
if not btc.empty and not dolar.empty:
    try:
        comparacao = pd.DataFrame({
            "BTC/USD": btc['Close'].tail(5).values.flatten(),
            "USD/BRL": dolar['Close'].tail(5).values.flatten()
        })
        st.dataframe(comparacao, width="100%", hide_index=True)
    except:
        st.info("Tabela temporariamente indisponível.")
else:
    st.warning("Dados insuficientes.")