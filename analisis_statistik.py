from pathlib import Path
import pandas as pd, numpy as np
from scipy.stats import pearsonr,spearmanr
root=Path(__file__).resolve().parent
out=root/'output/analisis'; out.mkdir(parents=True,exist_ok=True)
df=pd.read_csv(root/'data/clean/happiness_gdp.csv'); x=df['GDP per capita PPP']; y=df['Happiness']
if x.nunique()<2 or y.nunique()<2: raise ValueError('Constant variable')
df[['GDP per capita PPP','Happiness']].describe().to_csv(out/'deskriptif.csv')
results=[]
for name,a,fn in [('Pearson GDP',x,pearsonr),('Spearman GDP',x,spearmanr),('Pearson log GDP',np.log(x),pearsonr)]:
    r,p=fn(a,y); results.append({'Method':name,'n':len(df),'coefficient':r,'p_value':p,'reject_H0_at_0.05':p<.05})
pd.DataFrame(results).to_csv(out/'korelasi.csv',index=False)
lines=['H0: korelasi populasi = 0; H1: korelasi populasi tidak sama dengan 0. Alpha 0.05.','Spearman merupakan analisis utama; Pearson dan Pearson log GDP merupakan analisis tambahan.']
for r in results:
    lines.append(f"{r['Method']}: n={r['n']}, koefisien={r['coefficient']:.4f}, p={r['p_value']:.6g}; "+('H0 ditolak' if r['reject_H0_at_0.05'] else 'H0 gagal ditolak'))
lines.append('Hubungan statistik tidak membuktikan sebab-akibat. Hasil hanya berlaku untuk negara dengan data lengkap; pengujian bersifat eksploratif dan mengasumsikan observasi independen.')
(out/'hasil.txt').write_text('\n'.join(lines),encoding='utf-8'); print('\n'.join(lines))
