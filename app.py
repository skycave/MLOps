import pandas as pd
from sqlalchemy import create_engine
import pickle as pkl
import json
import requests
import time

DB_ID = "admin"
DB_PW = "admin"
DB_HOST = "172.18.0.3" # 실제 postgres 컨테이너의 IP Address
DB_PORT = "5432"
DB_NAME = "postgres"

test_table_name = "test"
pred_table_name = "predict"

while 1:
    engine = create_engine(f'postgresql://{DB_ID}:{DB_PW}@{DB_HOST}:{DB_PORT}/{DB_NAME}')    
    
    query = f"SELECT * FROM {test_table_name} ORDER BY RANDOM() LIMIT 1;"     
    df = pd.read_sql(query, engine)    
    
    dat = {"data": df.to_dict(orient="records")}
    
    response = requests.post(url = "https://fictional-space-acorn-r9r5rpq694359xw-8000.app.github.dev/predict",json=dat)
    
    pred = response.json()
    predicted_df = pd.DataFrame({
                        'id': df['ID'].values,  
                        'predict': pred['prediction'][0][0]
                        })
    
    predicted_df.to_sql(
                name=pred_table_name,
                con=engine,
                if_exists='append', 
                index=False)
    
    engine.dispose()
    time.sleep(1)