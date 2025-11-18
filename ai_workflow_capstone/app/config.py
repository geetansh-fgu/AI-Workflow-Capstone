import os
from pathlib import Path
ENV=os.getenv('ENV','development')
BASE_DIR=Path(__file__).resolve().parent.parent
MODEL_DIR=Path(os.getenv('MODEL_DIR',BASE_DIR/'models'))
MODEL_DIR.mkdir(parents=True,exist_ok=True)
TEST_MODE=os.getenv('TEST_MODE','0')=='1'
