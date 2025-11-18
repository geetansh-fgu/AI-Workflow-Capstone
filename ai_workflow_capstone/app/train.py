import pandas as pd
from .data import load
from .model import train
from .logger import get_logger
l=get_logger()
def main():d=load();X=d[[c for c in d if c!='target']];y=d.target;m=train(X,y);l.info(m)
if __name__=='__main__':main()
