from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import requests
import pandas as pd

root = Path(__file__).resolve().parent
raw = root / 'data/raw'
raw.mkdir(parents=True, exist_ok=True)
archive = raw / 'worldbank_gdp_download.zip'
url = 'https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.PP.KD?downloadformat=csv'
if not archive.exists():
    print('Downloading official World Bank CSV ZIP...', flush=True)
    r = requests.get(url, timeout=(15, 60))
    r.raise_for_status()
    with ZipFile(BytesIO(r.content)) as z:
        z.testzip()
    archive.write_bytes(r.content)
with ZipFile(archive) as z:
    name = next(n for n in z.namelist() if Path(n).name.startswith('API_NY.GDP.PCAP.PP.KD') and n.endswith('.csv'))
    meta = next(n for n in z.namelist() if Path(n).name.startswith('Metadata_Country') and n.endswith('.csv'))
    df = pd.read_csv(z.open(name), skiprows=4)
    countries = pd.read_csv(z.open(meta))
    codes = countries.loc[countries['Region'].notna() & countries['Region'].astype(str).str.strip().ne(''), 'Country Code']
    df = df[df['Country Code'].isin(codes)]
    if '2025' not in df.columns:
        raise RuntimeError('2025 GDP not available in this release; review research period before proceeding.')
    out = df.melt(id_vars=['Country Name','Country Code'], value_vars=['2023','2024','2025'], var_name='Year', value_name='GDP per capita PPP').rename(columns={'Country Name':'Country name','Country Code':'Country code'})
    out['Year'] = out['Year'].astype(int)
    out.to_csv(raw/'worldbank_gdp_2023_2025.csv', index=False)
    print(out.groupby('Year')['GDP per capita PPP'].count())
    print('GDP CSV saved:', len(out), 'rows')
