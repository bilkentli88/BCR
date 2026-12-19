import os,sys,hashlib,json
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
from zipfile import ZipFile
from io import BytesIO
import numpy as np,pandas as pd
from sklearn.linear_model import PoissonRegressor
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from scipy.special import pdtr,betainc
z=ZipFile(sys.argv[1])
for line in z.read('SHA256SUMS.txt').decode().splitlines():
 h,f=line.split(maxsplit=1)
 assert hashlib.sha256(z.read(f)).hexdigest()==h
def csv(path):return pd.read_csv(BytesIO(z.read(path)))
a='results/p5_confirmatory/'
b='results/p7_preoutcome/'
c='results/p7_prospective/'
L=json.loads(z.read(a+'FINAL_CONFIRMATORY_ANALYSIS_LOCK.json'))
Q=json.loads(z.read(b+'P7_FINAL_OUTCOME_BLIND_ANALYSIS_LOCK_R1.json'))
ratio=Q['cost_ratio_M2_over_V2']
assert np.isclose(ratio,L['costs']['M2']/L['costs']['V2_incremental'])
def H(s):return int.from_bytes(hashlib.sha256(s.encode()).digest()[:8],'big')
dev=pd.concat([csv('data/p5_benchmark/benchmark_'+s+'.csv') for s in ['train_80','validation_28']])
u,w,t=dev[['pre90_views','pre30_views','pre7_views']].to_numpy().T
X=np.c_[np.log1p(u),np.log1p(w),np.log1p(t),w/np.maximum(u,1),t/np.maximum(w,1)]
y=dev.future_query_multiplicity.to_numpy()
p=cross_val_predict(make_pipeline(StandardScaler(),PoissonRegressor(alpha=.1,max_iter=1000)),X,y,groups=dev.qid,cv=GroupKFold(5))
alpha=max(0,(((y-p)**2-p).sum()/(p*p).sum()))
print('NB2 dispersion',alpha)
def suffix(x):return x[...,::-1].cumsum(-1)[...,::-1]
def prep(m):
 rng=np.random.default_rng(571+len(m))
 neighbors=np.argsort(abs(m[:,None]-p),axis=1,kind='stable')[:,:15]
 draws=y[neighbors[np.arange(len(m)),rng.integers(15,size=(8192,len(m)))]]
 mc=suffix(draws*(m/draws.mean(0)))
 assert np.allclose(mc.mean(0),suffix(m))
 I=rng.integers(len(p),size=draws.shape)
 replay=suffix(y[np.take_along_axis(I,np.argsort(-p[I],axis=1,kind='stable'),1)])
 return mc,replay
def capped(mu,n,alpha=None):
 # E[U 1(U<n)] + n Pr(U>=n); size-biased count minus 1 has shifted shape.
 bound=np.maximum(n,1)
 if alpha is None:
  cdf=pdtr(bound-1,mu)
  prev=pdtr(np.maximum(bound-2,0),mu)
 else:
  r=1/np.maximum(alpha,1e-7)
  p=r/(r+mu)
  cdf=betainc(r,bound,p)
  prev=betainc(r+1,np.maximum(bound-1,1),p)
 y=mu*np.where(bound>1,prev,0)+bound*(1-cdf)
 if alpha is not None:y=np.where(alpha<1e-7,capped(mu,n),y)
 y=np.where(n==0,0,y)
 assert np.all(y>=-1e-6) and np.all(y<=np.minimum(n,mu)+1e-6)
 return y
allrows=[]; contrasts=[]; diagnostics=[]; traces=[]
for tag in ['P5','P7']:
 early=tag=='P5'
 if early:
  nested=ZipFile(BytesIO(z.read('audit_archives/P5c_B1_Heldout_Test_Outcomes_SEALED.zip')))
  labels=pd.read_csv(nested.open(next(n for n in nested.namelist() if n.endswith('.csv'))))
  df=csv(a+'heldout_preonly_58_LOCKED.csv').merge(labels,validate='1:1').sort_values(['predicted_future_query_demand','event_id'],ascending=[False,True])
  salt=L['query_order']['arrival_salt']; prim=L['primitive_binary_outcomes']['primitive_salt']
  budgets=[35,60,85];ref=csv(a+'confirmatory_budget_results.csv')
 else:
  df=csv(c+'P7_FINAL_WITH_POST90_REALIZED_DEMAND.csv').sort_values(['predicted_demand_rank','event_id'])
  salt=Q['query_arrival']['salt']
  def bits(name):return csv(b+name+'.csv').set_index('event_id').success.astype(str).str.lower().isin(['true','1']).to_dict()
  mt=bits('P7_M2_EVENT_LEVEL_OUTCOMES_PREDEMAND_R1'); vt=bits('P7_V2_EVENT_LEVEL_OUTCOMES_PREDEMAND')
  budgets=[60,88];ref=csv(b+'P7_FINAL_STRUCTURAL_BUDGET_GRID_PREOUTCOME.csv')
 m=df.predicted_future_query_demand.to_numpy();d=df.future_query_multiplicity.to_numpy(int)
 N=len(d);assert (N,d.sum())==((58,287) if early else (109,376))
 mc,replay=prep(m)
 diagnostics.append([tag,N,df.qid.nunique(),d.sum(),m.sum(),(m-d).mean(),abs(m-d).mean(),np.sqrt(((m-d)**2).mean()),pd.Series(m).corr(pd.Series(d),method='spearman'),m.min(),m.max()])
 qs=[]
 for j,row in enumerate(df.itertuples()):
  e=row.event_id
  for l in range(1,d[j]+1):
   if early:
    M=H(f'{prim}|{e}|M2')/2**64<1
    V=H(f'{prim}|{e}|{l}|V2')/2**64<.95
    S=H(f'{prim}|{e}|{l}|STALE')/2**64<1/60
   else:M,V,S=mt[e],vt[e],False
   qs.append((H(f'{salt}|{e}|{l}'),e,l,row.qid,j,M,V,S))
 q=pd.DataFrame(sorted(qs),columns='arrival event_id query_index qid rank M V S'.split())
 ids=np.unique(q.qid,return_inverse=True)[1]
 weights=np.random.default_rng(517).multinomial(ids.max()+1,np.ones(ids.max()+1)/(ids.max()+1),5000)
 def payoff(left,n):return -59/60*left+(.95-1/60)*np.minimum(left,n)
 for pct in range(20,99):
  budget=N*pct/100; k=np.arange(int(budget)+1);n=np.floor((budget-k)*ratio+1e-12).astype(int)
  mu=suffix(m)[k];disp=alpha*suffix(m*m)[k]/mu**2
  caps={'point':np.minimum(mu,n),'poisson':capped(mu,n),'nb':capped(mu,n,disp),'mc':np.minimum(mc[:,:len(k)],n).mean(0)}
  choice={key:np.argmax(-59/60*mu+(.95-1/60)*v) for key,v in caps.items()}
  choice['replay']=payoff(replay[:,:len(k)],n).mean(0).argmax()
  choice['max']=k[-1]
  for f in [0,25,50,75]:choice['f'+str(f)]=int(np.floor(budget*f/100+1e-12))
  choice['demand_oracle']=payoff(suffix(d)[k],n).argmax()
  def score(j):
   maintained=q['rank'].values<j
   repair=(~maintained)&(np.cumsum(~maintained)<=n[j])
   return np.where(maintained,q.M,np.where(repair,q.V,q.S)).astype(int)
  values=np.array([score(j) for j in k])
  choice['outcome_oracle']=values.sum(1).argmax()
  if not early or pct in budgets:
   rr=ref.loc[np.isclose(ref.budget_fraction,pct/100)].iloc[0]
   assert choice['point']==rr.adaptive_k,(pct,choice['point'],rr.adaptive_k)
   if early:
    for f,key in zip([0,.25,.5,.75,1],['f0','f25','f50','f75','max']):
     assert np.isclose(values[choice[key]].mean(),rr[f'fixed_{f:.2f}_CGS'])
  for key,j in choice.items():
   allrows.append([tag,pct/100,pct in budgets,key,j,n[j],min(n[j],suffix(d)[j]),values[j].sum(),len(q),values[j].mean()])
  if pct not in budgets:continue
  pairs=q[['event_id','qid','query_index']].copy()
  pairs['sample']=tag;pairs['budget']=pct/100
  for key,j in choice.items():pairs[key]=values[j]
  traces.append(pairs)
  if not early and pct==88:
   orig=csv(c+'P7_MIXED_POLICY_QUERY_OUTCOMES_PAIRED.csv')
   for col,other in [('event_id','event_id'),('query_index','query_index'),('point','adaptive_success'),('max','fixed1_success')]:
    assert np.array_equal(pairs[col],orig[other])
  for key in ['point','poisson','nb','mc','replay']:
   for refkey in ['point','max','replay']:
    if key==refkey:continue
    diff=(pairs[key]-pairs[refkey]).values
    boot=100*(weights@np.bincount(ids,weights=diff))/(weights@np.bincount(ids))
    contrasts.append([tag,pct/100,key,refkey,sum(diff>0),sum(diff<0),100*diff.mean(),*np.percentile(boot,[2.5,97.5])])
pd.concat(traces).to_csv('queries.csv',index=False)
pd.DataFrame(diagnostics,columns='sample events entities queries predicted bias MAE RMSE rho minimum maximum'.split()).to_csv('forecast.csv',index=False)
pd.DataFrame(contrasts,columns='sample budget policy comparator wins losses delta_pp lo hi'.split()).to_csv('contrasts.csv',index=False)
R=pd.DataFrame(allrows,columns='sample budget focal policy k capacity used successes queries CGS'.split())
R.to_csv('grid.csv',index=False)
F=R[R.focal & R.policy.isin(['max','replay','point','mc','poisson','nb','outcome_oracle'])]
F.to_csv('focal.csv',index=False)
print(F.pivot(index=['sample','budget'],columns='policy',values=['k','successes']).to_string())
