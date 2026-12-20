from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
for name in ['scrape_gdp.py','clean_data.py','analisis_statistik.py','visualisasi.py']:
    print('\n=== '+name+' ===',flush=True)
    subprocess.run([sys.executable,str(root/name)],cwd=root,check=True)
print('SELESAI. Periksa output dan excluded_countries.csv.')
