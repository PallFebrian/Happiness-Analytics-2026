from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
marker=root/'dokumentasi/integration_success.txt'
marker.unlink(missing_ok=True)
for name in ['scrape_happiness.py','scrape_tabel_happiness.py','validate_happiness.py','scrape_gdp.py','clean_data.py','analisis_statistik.py','visualisasi.py']:
    print('\n=== '+name+' ===',flush=True)
    subprocess.run([sys.executable,str(root/name)],cwd=root,check=True)
print('SELESAI. Periksa output dan excluded_countries.csv.')

marker.write_text('Integrated pipeline completed',encoding='utf-8')
