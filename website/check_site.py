"""Validate the static snapshot and local asset links; optionally compare with its source checkout."""
from pathlib import Path
from html.parser import HTMLParser
import json,math,re,csv,argparse,xml.etree.ElementTree as E
ROOT=Path(__file__).resolve().parent;DIST=ROOT/'dist' if (ROOT/'dist').exists() else ROOT
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.sources=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for key in ['src','href']:
   if key in a:self.links.append(a[key])
  if 'data-source' in a:self.sources.append(a['data-source'])
def check(repository=None):
 p=json.loads((DIST/'data/project.json').read_text());nlinks=0
 for file in DIST.glob('*.html'):
  parser=Links();parser.feed(file.read_text())
  for link in parser.links:
   if link.startswith(('#','http:','https:','data:')):continue
   assert (file.parent/link.split('#')[0]).is_file(),(file,link);nlinks+=1
  if repository:
   for source in parser.sources:assert (repository/source).is_file(),source
 for row in p['country_windows']:
  assert int(row['negative']+row['neutral']+row['positive'])==row['included']
  assert row['included']+row['exclude']==row['all_posts']
  assert math.isclose(row['positive_pct'],row['positive']/row['included']*100,abs_tol=1e-10)
  assert 0<=row['positive_pct']<=100
 assert len(p['country_windows'])==25
 assert set(p['adjusted_positive'])==set(p['country_order'])
 m=p['confusion'];n=sum(map(sum,m));assert n==142
 f1=[]
 for i in range(3):
  tp=m[i][i];actual=sum(m[i]);predicted=sum(row[i] for row in m)
  f1.append(2*tp/(actual+predicted))
 assert math.isclose(sum(f1)/3,p['test']['linear_svc']['macro_f1'],abs_tol=1e-12)
 assert math.isclose(sum(m[i][i] for i in range(3))/n,p['test']['linear_svc']['accuracy'])
 assert sum(m[1])==15 and m[1][1]==4
 assert len(p['model_steps'])==10
 svg=E.fromstring((DIST/'assets/modeling-workflow.svg').read_text())
 assert svg.attrib['viewBox']=='0 0 1500 2600'
 if repository:
  source=repository/'data/processed/sentiment_cleaned.csv';labels=repository/'data/reviewed/adjudicated.csv'
  import hashlib
  assert hashlib.sha256(source.read_bytes()).hexdigest()==p['provenance']['cleaned_sha256']
  assert hashlib.sha256(labels.read_bytes()).hexdigest()==p['provenance']['labels_sha256']
  with (repository/'reports/final/model/development_summary.csv').open() as f:
   for r in csv.DictReader(f):
    if r['variant']=='without_hashtags':assert math.isclose(float(r['mean']),p['development_macro_f1'][r['model']])
 result={'status':'passed','country_window_rows':25,'reserved_metrics_recalculated_from_confusion':True,'local_asset_links_checked':nlinks,'workflow_steps':10,'source_snapshot':p['source_commit'],'no_new_model_inference':True}
 print(json.dumps(result,indent=2));return result
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--repository',type=Path);a=parser.parse_args();check(a.repository)
