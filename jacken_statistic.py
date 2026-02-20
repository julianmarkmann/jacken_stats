import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="Julian's Jacken-Tracker", layout="wide")

# DEIN PRIVATES PASSWORT
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Julian's Jacken-Tracker")
    pw = st.text_input("Passwort:", type="password", help="Nur für Julian")
    
    if st.button("Einloggen") and pw == "stockholm2026":
        st.session_state.logged_in = True
        st.rerun()
    st.stop()

# ✅ DASHBOARD (nur mit Passwort)
st.sidebar.success("✅ Julian eingeloggt")
st.title("👕 Jacken-Tracker")

CSV_FILE = "jacken_observations.csv"

# ➕ EINFACHES FORMULAR
st.header("➕ Neuer Eintrag")
with st.form("form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        geschlecht = st.radio(" ", ["👩 Frau", "👨 Mann"], horizontal=True)
    with col2:
        alter = st.slider("Alter", 0, 120, 30)
    
    if st.form_submit_button("💾 Speichern", type="primary"):
        new_data = {
            "Datum": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Geschlecht": geschlecht.replace("👩 ", "").replace("👨 ", ""),
            "Alter": alter
        }
        
        if os.path.exists(CSV_FILE):
            df = pd.read_csv(CSV_FILE)
        else:
            df = pd.DataFrame(columns=["Datum", "Geschlecht", "Alter"])
        
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        st.success("✅ Gespeichert!")
        st.balloons()
        st.rerun()

# 📊
st.header("📊 Alle Daten")
if os.path.exists(CSV_FILE):
    df = pd.read_csv(CSV_FILE)
    st.dataframe(df, use_container_width=True)
    
    col1, col2, col3 = st.columns(3)
    with col1: st.metric("Total", len(df))
    with col2: st.metric("Ø Alter", f"{df['Alter'].mean():.0f}")
    with col3: st.metric("Frauen", len(df[df['Geschlecht']=='Frau']))
    
    csv = df.to_csv(index=False).encode()
    st.download_button("📥 CSV", csv, "jacken_stats.csv", use_container_width=True)

st.caption("👤 Nur Julian • Passwort: stockholm2026")
