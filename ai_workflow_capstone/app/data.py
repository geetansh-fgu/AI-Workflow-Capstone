import pandas as pd
from pathlib import Path
from .config import BASE_DIR

def load():return pd.read_csv(BASE_DIR/'data'/'sample.csv')
def ingest(src,dst):pd.read_csv(src).to_csv(dst,index=False)
