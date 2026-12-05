@echo off
cd /d "%~dp0"
if not exist "data\vectors.npy" (
    echo Word vectors not found in data\ — building them now...
    python setup_data.py
)
streamlit run app.py
pause
