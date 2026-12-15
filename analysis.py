import pandas as pd
import numpy as np
from scipy.stats import t, spearmanr
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
out=Path("output")
out.mkdir(exist_ok=True)
d=pd.read_csv("raw.csv.gz",skiprows=[1],usecols=['SEASON','SID','USA_WIND','USA_STATUS','BASIN','TRACK_TYPE'],keep_default_na=False,low_memory=False)
print(len(d),d.SEASON.max())
d=d[d.SEASON.between(1980,2025)].copy()
d.USA_WIND=pd.to_numeric(d.USA_WIND,errors='coerce')
print(len(d),d.USA_WIND.describe(),d.BASIN.value_counts(),d.TRACK_TYPE.value_counts())
assert d.SID.str.strip().ne('').all()
d['tropical']=d.USA_WIND.where(d.USA_STATUS.isin(['TD','TS','HU']) & d.BASIN.eq('NA'))
s=d.groupby(['SEASON','SID']).agg(peak=('USA_WIND','max'),tropical=('tropical','max'),rows=('SID','size'))
s.to_csv(out/'storms.csv')
print(s.describe())
a=s.groupby(level=0).agg(count=('peak','size'),median=('peak','median'),mean=('peak','mean'),strict=('tropical','count'),wind=('tropical','median'),valid=('peak','count'))
for threshold in [64,96]:
    a[str(threshold)]=s.peak.ge(threshold).groupby(level=0).sum()
a["share"]=100*a["96"]/a["count"]
a["max"]=s.peak.groupby(level=0).max()
print(pd.concat([a.iloc[:23].mean(),a.iloc[23:].mean()],axis=1),a.loc[[1983,1998,2005,2006,2020]])
a.to_csv(out/'seasons.csv')
print(a[['count','median']].T.to_string(),a.describe(),a.iloc[:23].mean(),a.iloc[23:].mean())
def fit(y):
    # Linear trend per decade with HC3 leverage-adjusted standard error.
    x=(y.index.to_numpy()-1980)/10
    X=np.column_stack([np.ones(len(x)),x])
    A=np.linalg.inv(X.T@X)@X.T
    b=A@y.values
    e=y.values-X@b
    h=np.diag(X@A)
    se=np.linalg.norm(A[1]*e/(1-h))
    q=t.ppf(.975,len(x)-2)*se
    return [b[0],b[1],b[1]-q,b[1]+q,2*t.sf(abs(b[1]/se),len(x)-2),1-e@e/np.sum((y-y.mean())**2),np.corrcoef(e[1:],e[:-1])[0,1],spearmanr(x,y).statistic]
results={}
for col in a.drop(columns="valid"):
    y=a[col]
    for start in [1980,1990,2000]:
        results[col+str(start)]=fit(y.loc[start:])
    if col in ['count','median']:
        loo=pd.Series({i:fit(y.drop(i))[1] for i in y.index})
        print(col,loo.min(),loo.idxmin(),loo.max(),loo.idxmax(),fit(y.drop([2005,2020])))
        loo.to_csv(out/(col+'_leave_one_out.csv'))
r=pd.DataFrame.from_dict(results,orient='index',columns='intercept slope low high p R2 lag1 rho'.split())
print(r.round(4))
r.to_csv(out/'models.csv')
import statsmodels.api as sm
years=s.index.get_level_values(0).to_numpy()
for y in [s.peak,a['count'],a['median']]:
    storm=len(y)==len(s)
    X=sm.add_constant(((years if storm else y.index.to_numpy())-1980)/10)
    model=sm.OLS(y.values,X).fit(use_t=True,**(dict(cov_type='cluster',cov_kwds=dict(groups=years)) if storm else dict(cov_type='HAC',cov_kwds=dict(maxlags=2,use_correction=True))))
    print(y.name,model.params,model.conf_int()[1],model.pvalues[1])
    if not storm: np.testing.assert_allclose(model.params,fit(y)[:2])
assert len(s)==743 and len(d)==41500 and len(a)==46
assert a.loc[1998,'median']==82.5 and a.loc[[2005,2020],'count'].eq(31).all()
a.groupby(a.index>=2003).mean().to_csv(out/'periods.csv')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
for col in ['count','median','96','peak','diagnostics']:
    fig,ax=plt.subplots(figsize=(7.4,3.15))
    x=a.index.to_numpy()
    teal='#087975'
    orange='#bf4824'
    if col=='diagnostics':
        for key,c in [('count',teal),('median',orange)]:
            e=a[key]-fit(a[key])[0]-fit(a[key])[1]*(x-1980)/10
            ax.plot(x,e/e.std(),'.-',lw=1,label=key.capitalize(),color=c)
        ax.axhline(0,color='grey',lw=.7)
        ax.legend(ncol=2,frameon=False,loc='upper left')
        ax.set_ylabel('Residual / sample SD')
    else:
        if col=='peak':
            ax.scatter(years,s.peak,s=14,alpha=.34,color=teal,linewidths=0)
            b=sm.OLS(s.peak.values,sm.add_constant((years-1980)/10)).fit().params
        else:
            b=fit(a[col])
            if col=='median': ax.plot(x,a[col],'o-',ms=4,lw=1.4,color=teal)
            else: ax.bar(x,a[col],color=teal,width=.78)
        ax.plot(x,b[0]+b[1]*(x-1980)/10,color=orange,lw=2)
        ax.set_ylabel({'count':'Storms','median':'Seasonal median (kt)','peak':'Storm peak (kt)','96':'Storms reaching 96 kt'}[col])
    ax.set_xticks(range(1980,2026,5))
    ax.set_xlim(1979,2026)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dae4e7')
    ax.tick_params(length=0,pad=6)
    fig.tight_layout()
    fig.savefig(out/(col+'.png'),dpi=180)
    plt.close(fig)
# Full precision numeric tables for comparison with the typeset values.
pd.Series([len(pd.read_csv('raw.csv.gz',skiprows=[1],usecols=['SID'])),len(d),d.USA_WIND.count(),len(s),len(a)],index=['raw','period','wind','storms','seasons']).to_csv(out/'table1.csv')
a.groupby(np.where(a.index<2003,'1980–2002','2003–2025')).mean()[['count','64','96','median']].to_csv(out/'table2.csv')
r.loc[['count1980','median1980']].to_csv(out/'table3.csv')
r.loc[['641980','961980','share1980','max1980']].to_csv(out/'table4.csv')
r.loc[['count1980','median1980','count1990','median1990','count2000','median2000','strict1980','wind1980']].to_csv(out/'table5.csv')
for key in ['count','median','96','share','max','mean','strict','wind']:
    check=sm.OLS(a[key].values,sm.add_constant((a.index.to_numpy()-1980)/10)).fit(cov_type='HC3',use_t=True)
    np.testing.assert_allclose(check.conf_int()[1],fit(a[key])[2:4])
print('HC3 cross-checks passed')
