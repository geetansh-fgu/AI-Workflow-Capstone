import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from pathlib import Path
from .config import MODEL_DIR

def train(X,y):
 Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.2,random_state=42)
 b=DummyRegressor().fit(Xtr,ytr)
 r=RandomForestRegressor(n_estimators=50,random_state=42).fit(Xtr,ytr)
 for n,m in {'baseline':b,'model':r}.items():pickle.dump(m,open(Path(MODEL_DIR)/f'{n}.pkl','wb'))
 return {
  'baseline':mean_squared_error(yte,b.predict(Xte)),
  'model':mean_squared_error(yte,r.predict(Xte))
 }

def load(name='model'):
 return pickle.load(open(Path(MODEL_DIR)/f'{name}.pkl','rb'))

def pred(m,X):return m.predict(X)
