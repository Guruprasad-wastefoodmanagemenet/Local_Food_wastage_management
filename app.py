import os, sqlite3, pandas as pd, streamlit as st
from queries import QUERIES
import init_db; init_db.ensure_db()
DB_PATH = os.environ.get('DB_PATH','foodwaste.db')
def get_conn(): return sqlite3.connect(DB_PATH, check_same_thread=False)
def run_query(sql):
    conn = get_conn(); df = pd.read_sql_query(sql, conn); conn.close(); return df
st.title('Local Food Wastage Management System - Minimal')
for title, sql in QUERIES.items():
    st.subheader(title)
    st.dataframe(run_query(sql))
