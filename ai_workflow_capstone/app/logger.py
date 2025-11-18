import logging,sys
from logging.handlers import RotatingFileHandler
logger=logging.getLogger('ai')
logger.setLevel(logging.INFO)
f=logging.Formatter('%(asctime)s %(levelname)s %(message)s')
ch=logging.StreamHandler(sys.stdout)
ch.setFormatter(f)
logger.addHandler(ch)
fh=RotatingFileHandler('logs/app.log',maxBytes=1000000,backupCount=3)
fh.setFormatter(f)
logger.addHandler(fh)
def get_logger():return logger
