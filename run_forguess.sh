#!/usr/bin/env bash
cd "$(dirname "$0")"
if [ ! -f "data/vectors.npy" ]; then
    echo "Word vectors not found in data/ — building them now..."
    python3 setup_data.py
fi
streamlit run app.py
