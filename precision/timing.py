import os
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
import sys,json,zipfile,hashlib
import numpy as np,pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import PoissonRegressor
from sklearn.pipeline import make_pipeline
z=zipfile.ZipFile(sys.argv[1])
def read(f):return pd.read_csv(z.open(f+'.csv'))
t,v=[read('data/p5_benchmark/benchmark_'+k) for k in ['train_80','validation_28']]
d=pd.concat([t,v])
x=read('results/p5_confirmatory/heldout_preonly_58_LOCKED')
l=json.loads(z.read('results/p5_confirmatory/FINAL_CONFIRMATORY_ANALYSIS_LOCK.json'))
ratio=l['costs']['M2']/l['costs']['V2_incremental']
salt=l['primitive_binary_outcomes']['primitive_salt']
day=lambda df:pd.to_datetime(df.event_timestamp,utc=True).dt.normalize()
def eligible(a,b):return day(a)+pd.Timedelta(days=90)<day(b).min()
print('overlap train vs validation, dev vs test',sum(~eligible(t,v)),sum(~eligible(d,x)))
q=pd.read_csv('queries.csv')
q=q[(q['sample']=='P5')&(q.budget==.35)].copy()
def H(a):return int.from_bytes(hashlib.sha256(a.encode()).digest()[:8],'big')/2**64
V=np.array([H(f'{salt}|{e}|{j}|V2')<.95 for e,j in zip(q.event_id,q.query_index)])
S=np.array([H(f'{salt}|{e}|{j}|STALE')<1/60 for e,j in zip(q.event_id,q.query_index)])
def feat(a):
 u,w,t=a[['pre90_views','pre30_views','pre7_views']].to_numpy().T
 return np.c_[np.log1p(u),np.log1p(w),np.log1p(t),w/np.maximum(u,1),t/np.maximum(w,1)]
rows=[]
for name,a in [('full',d),('purged',d[eligible(d,x)])]:
 p=make_pipeline(StandardScaler(),PoissonRegressor(alpha=.1,max_iter=1000)).fit(feat(a),a.future_query_multiplicity).predict(feat(x))
 if name=='full':assert np.allclose(p,x.predicted_future_query_demand,atol=1e-7)
 order=np.lexsort((x.event_id.values,-p))
 rank=q.event_id.map(dict(zip(x.event_id,np.argsort(order)))).values
 for b in [.35,.6,.85]:
  k=np.arange(int(len(x)*b)+1);n=np.floor((len(x)*b-k)*ratio).astype(int)
  left=p[order][::-1].cumsum()[::-1][k]
  j=np.argmax(-59/60*left+(.95-1/60)*np.minimum(n,left))
  def score(j):
   u=rank>=j
   return np.where(u,np.where(u.cumsum()<=n[j],V,S),True).sum()
  rows.append([name,len(a),b,j,score(j),max(score(int(b*len(x)*f)) for f in [0,.25,.5,.75,1])])
r=pd.DataFrame(rows,columns='fit events b k successes best_fixed'.split())
print(r);assert list(r.successes[:3])==[161,240,279]
r.to_csv('timing.csv',index=False)
