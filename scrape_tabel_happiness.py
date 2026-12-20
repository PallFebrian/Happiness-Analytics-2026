"""Gallup HTML table extraction, adapted from HanumKhumaira/statistika-world-happiness."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, requests, pandas as pd
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parent
URL='https://www.gallup.com/analytics/349487/world-happiness-report.aspx'
def parse(html):
    tables=BeautifulSoup(html,'html.parser').find_all('table')
    matches=[t for t in tables if all(s in ' '.join(c.get_text(' ',strip=True).lower() for c in t.find_all('th')) for s in ['life evaluation score','happiness ranking'])]
    if len(matches)!=1: raise ValueError('Expected exactly one happiness table')
    rows=[]
    for tr in matches[0].find_all('tr'):
        cells=[c.get_text(' ',strip=True) for c in tr.find_all('td')]
        if not cells: continue
        if len(cells)!=3: raise ValueError(f'Unexpected row: {cells}')
        rows.append((cells[0],float(cells[1].replace(',','')),int(cells[2].replace(',',''))))
    d=pd.DataFrame(rows,columns=['Country name','Happiness','Rank'])
    if d.empty or d['Rank'].duplicated().any() or d['Country name'].duplicated().any() or not d.Happiness.between(0,10).all(): raise ValueError('Invalid HTML data')
    return d
if __name__=='__main__':
    doc=ROOT/'dokumentasi'; raw=ROOT/'data/raw'; doc.mkdir(exist_ok=True); raw.mkdir(parents=True,exist_ok=True)
    log={'url':URL,'time_utc':datetime.now(timezone.utc).isoformat(),'status':'failed'}
    try:
        r=requests.get(URL,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en;q=0.9'},timeout=45); log['http_status']=r.status_code; r.raise_for_status()
        (doc/'gallup_source.html').write_bytes(r.content); log['sha256']=hashlib.sha256(r.content).hexdigest()
        d=parse(r.text); d.to_csv(raw/'happiness_scraping_html.csv',index=False); log.update(status='success',rows=len(d)); print(log)
    except Exception as e:
        log['error']=str(e); raise
    finally: (doc/'gallup_scraping.json').write_text(json.dumps(log,indent=2),encoding='utf-8')
