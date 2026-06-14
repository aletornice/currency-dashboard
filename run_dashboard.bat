@echo off
echo =============================================
echo    Iniciando Dashboard BTC + Dólar
echo =============================================

:: Ativa o ambiente virtual
call venv\Scripts\activate.bat

start http://localhost:8501

:: Executa o Streamlit
streamlit run dashboard_crypto.py --server.headless true

pause
