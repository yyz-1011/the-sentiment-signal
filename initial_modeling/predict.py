"""Predict a supplied emotion label with the development-fitted initial model."""
from pathlib import Path
import argparse
import re
import joblib

def predict(text, artifact_path):
    artifact=joblib.load(artifact_path)
    prepared=re.sub(r'#\w+','',text)
    return artifact['pipeline'].predict([prepared])[0]

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--text',required=True)
    p.add_argument('--model',type=Path,default=Path(__file__).resolve().parent/'initial_model.joblib')
    a=p.parse_args();print(predict(a.text,a.model))
