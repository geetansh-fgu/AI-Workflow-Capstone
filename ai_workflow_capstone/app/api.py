from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import pandas as pd
from .model import load,pred
from .data import load as load_data
from prometheus_client import Counter,Histogram,generate_latest

app=FastAPI()
REQ=Counter('req','requests')
LAT=Histogram('lat','latency')
class Req(BaseModel):country:str|None=None;features:dict|None=None

@app.get('/health')
def h():return{'ok':True}
@app.get('/metrics')
def m():return generate_latest()
@app.post('/predict')
def p(r:Req):
 REQ.inc()
 with LAT.time():
  m=load()
  if r.features:
   X=pd.DataFrame([r.features]);return{'pred':pred(m,X).tolist()}
  d=load_data()
  if r.country:
   d=d[d.country==r.country]
   if d.empty:raise HTTPException(404)
  X=d[[c for c in d if c not in ['target','country']]]
  return{'pred':pred(m,X).tolist()}
