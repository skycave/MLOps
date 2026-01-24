import json
import pickle as pkl
import catboost
import pandas as pd

with open("model.pkl","rb") as f:
    model = pkl.load(f)

with open("config.json","r") as f:
    config = json.load(f)

dat = pd.read_csv("Test.csv")

ycol = config['ycol']
xcols = config['xcols']
cat_cols = config['cat_cols']

dat = dat.dropna()
pred = model.predict(dat[xcols])
pd.DataFrame(pred, columns=ycol).to_csv("predict.csv", index=False)
