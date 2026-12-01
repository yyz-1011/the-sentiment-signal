"""Use the development-fitted reconstruction of the frozen three-class pipeline."""
from pathlib import Path
import argparse,re
import joblib
ROOT=Path(__file__).resolve().parents[1]
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--text',required=True)
    p.add_argument('--model',type=Path,default=ROOT/'reports/final/model/final_polarity_pipeline.joblib')
    a=p.parse_args();artifact=joblib.load(a.model)
    print(artifact['pipeline'].predict([re.sub(r'#\w+','',a.text)])[0])
