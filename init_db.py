import os, sqlite3, pandas as pd
DB_PATH = os.environ.get('DB_PATH', 'foodwaste.db')
def ensure_db():
    conn = sqlite3.connect(DB_PATH)
    with open(os.path.join('sql','schema.sql'), 'r', encoding='utf-8') as f:
        conn.executescript(f.read())
    cur = conn.cursor()
    for t, csv in [('providers','providers_data.csv'),('receivers','receivers_data.csv'),('food_listings','food_listings_data.csv'),('claims','claims_data.csv')]:
        cur.execute(f'SELECT COUNT(*) FROM {t}')
        if cur.fetchone()[0]==0:
            df = pd.read_csv(os.path.join('data', csv))
            df.to_sql(t, conn, if_exists='append', index=False)
    conn.commit(); conn.close()
if __name__ == '__main__': ensure_db()
