import pandas as pd
from sqlalchemy import create_engine, text

DB_ID = "admin"
DB_PW = "admin"    
DB_PORT = "5432"
DB_HOST = "172.18.0.2"
DB_NAME = "postgres"
table_name = "steel"

engine = create_engine(f'postgresql://{DB_ID}:{DB_PW}@{DB_HOST}:{DB_PORT}/{DB_NAME}')
df = pd.read_csv('dash/steel.csv')
df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)

engine.dispose()