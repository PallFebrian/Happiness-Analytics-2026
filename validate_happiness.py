from pathlib import Path
import pandas as pd, unicodedata, re, json
ROOT=Path(__file__).resolve().parent
ALIASES={'taiwan':'taiwan province of china','south korea':'republic of korea','korea south':'republic of korea','czech republic':'czechia','turkey':'turkiye','hong kong':'hong kong sar of china','hong kong sar china':'hong kong sar of china','palestine':'state of palestine','moldova':'republic of moldova','ivory coast':'cote divoire','cote d ivoire':'cote divoire','congo brazzaville':'congo','congo kinshasa':'dr congo','democratic republic of the congo':'dr congo','republic of the congo':'congo','russian federation':'russia','viet nam':'vietnam','lao pdr':'laos'}
ALIASES.update({'united states of america': 'united states', 'united kingdom of great britain and northern ireland': 'united kingdom', 'the dominican republic': 'dominican republic', 'hong kong s a r of china': 'hong kong sar of china', 'lao people s democratic republic': 'laos', 'the republic of the congo': 'congo', 'the comoros': 'comoros', 'the democratic republic of the congo': 'dr congo'})
def key(s):
    s=''.join(c for c in unicodedata.normalize('NFKD',str(s).casefold()) if not unicodedata.combining(c)); s=re.sub(r'[^a-z0-9]+',' ',s).strip(); return ALIASES.get(s,s)
def validate(h,g):
    for d in (h,g):
        if d[['Country name','Rank','Happiness']].isna().any().any() or d.Rank.duplicated().any() or d['Country name'].map(key).duplicated().any() or not d.Happiness.between(0,10).all(): raise ValueError('Invalid source data')
    m=h.merge(g,on='Rank',how='outer',suffixes=('_official','_html'),indicator=True,validate='one_to_one')
    m['difference']=(m.Happiness_official-m.Happiness_html).abs(); m['valid']=m['_merge'].eq('both') & m['Country name_official'].map(key).eq(m['Country name_html'].map(key)) & m.difference.le(.0011)
    return m
if __name__=='__main__':
    raw=ROOT/'data/raw'; doc=ROOT/'dokumentasi'
    log=json.loads((doc/'gallup_scraping.json').read_text()); assert log['status']=='success'
    h=pd.read_excel(raw/'WHR26_Data_Figure_2.1.xlsx'); h=h.loc[h.Year.eq(2025),['Country name','Rank','Life evaluation (3-year average)']].rename(columns={'Life evaluation (3-year average)':'Happiness'})
    g=pd.read_csv(raw/'happiness_scraping_html.csv'); m=validate(h,g); m.to_csv(doc/'validasi_scraping.csv',index=False)
    print('Validated:',int(m.valid.sum()),'Mismatch:',int((~m.valid).sum()))
    if not m.valid.all(): raise RuntimeError('Validation failed; inspect validasi_scraping.csv and review country aliases')
    # Retain official precision after mandatory HTML validation.
    h.to_csv(raw/'happiness_validated.csv',index=False)
