import pandas as pd
from app.model import train,load,pred

def test():
 d=pd.DataFrame({'f1':[1,2,3],'f2':[2,3,4],'target':[5,6,7]})
 m=train(d[['f1','f2']],d.target)
 model=load()
 assert len(pred(model,d[['f1','f2']]))==3
