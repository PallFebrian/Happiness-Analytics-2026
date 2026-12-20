from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parent
raw=root/'data/raw'; clean=root/'data/clean'; clean.mkdir(parents=True,exist_ok=True)
h=pd.read_csv(raw/'happiness_validated.csv')
assert not h['Country name'].duplicated().any(), 'Duplicate country in WHR'
g=pd.read_csv(raw/'worldbank_gdp_2023_2025.csv')
assert not g.duplicated(['Country code','Year']).any(), 'Duplicate GDP observation'
alias={'Russia':'Russian Federation','Iran':'Iran, Islamic Rep.','Venezuela':'Venezuela, RB','Egypt':'Egypt, Arab Rep.','Yemen':'Yemen, Rep.','South Korea':'Korea, Rep.','North Korea':'Korea, Dem. People’s Rep.','Slovakia':'Slovak Republic','Czech Republic':'Czechia','Turkey':'Turkiye','Türkiye':'Turkiye','Kyrgyzstan':'Kyrgyz Republic','Laos':'Lao PDR','Vietnam':'Viet Nam','Hong Kong S.A.R. of China':'Hong Kong SAR, China','Hong Kong':'Hong Kong SAR, China','Palestine':'West Bank and Gaza','State of Palestine':'West Bank and Gaza','Congo (Brazzaville)':'Congo, Rep.','Congo (Kinshasa)':'Congo, Dem. Rep.','Gambia':'Gambia, The','Bahamas':'Bahamas, The','Ivory Coast':"Cote d'Ivoire",'Taiwan Province of China':'Taiwan, China'}
alias.update({'Republic of Korea':'Korea, Rep.','Republic of Moldova':'Moldova','Hong Kong SAR of China':'Hong Kong SAR, China','Côte d’Ivoire':"Cote d'Ivoire",'Somalia':'Somalia, Fed. Rep.','Congo':'Congo, Rep.','DR Congo':'Congo, Dem. Rep.'})
# Exact matching after explicit aliases; no fuzzy guesses.
h['key']=h['Country name'].replace(alias).str.strip().str.casefold()
g['key']=g['Country name'].str.strip().str.casefold()
p=g.pivot(index='key',columns='Year',values='GDP per capita PPP').reindex(columns=[2023,2024,2025]); p.columns=['GDP_2023','GDP_2024','GDP_2025']
m=h.merge(p,left_on='key',right_index=True,how='left',validate='one_to_one')
cols=list(p.columns); m['GDP per capita PPP']=m[cols].mean(axis=1,skipna=False)
valid=m[cols].gt(0).all(axis=1)&m['Happiness'].between(0,10)
m['Exclusion reason']=m.apply(lambda row: '; '.join([c+' missing' if pd.isna(row[c]) else c+' nonpositive' for c in cols if pd.isna(row[c]) or row[c]<=0]+(['Invalid happiness'] if not 0<=row['Happiness']<=10 else [])),axis=1)
m.loc[~valid].to_csv(clean/'excluded_countries.csv',index=False)
m.loc[valid].drop(columns=['key','Exclusion reason']).to_csv(clean/'happiness_gdp.csv',index=False)
print('WHR 2025:',len(h),'Included:',valid.sum(),'Excluded:',(~valid).sum())
print(m.loc[~valid,['Country name']+cols].to_string(index=False))
if valid.sum()<3: raise RuntimeError('Insufficient complete observations')
