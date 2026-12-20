from pathlib import Path
import sys, subprocess, json
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
from appearance import appearance
st.set_page_config(page_title='World Happiness Analytics 2026', page_icon=':material/analytics:', layout='wide')
with st.sidebar:
    st.markdown('<div class="brand-mark"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 3v18h18M7 15l4-5 4 3 5-7"/></svg></div><div class="brand">Happiness Analytics</div><div class="brand-sub">Research workspace · 2026</div>',unsafe_allow_html=True)
    st.divider()
    icons = {'Overview':'dashboard','Data Collection':'database','Data Cleaning':'filter_alt','Exploratory Data Analysis':'query_stats','Statistical Analysis':'analytics','Conclusion':'description'}
    menu = st.radio('Navigasi', list(icons), format_func=lambda v: f':material/{icons[v]}:  {v}', label_visibility='collapsed')
    st.divider()
    mode = st.radio('Tampilan', ['Light','Dark'], horizontal=True, key='appearance_mode')
    st.caption('Kelompok 6 · Statistik semester 5')
    st.caption('World Happiness Report / World Bank WDI')
palette = appearance(mode)
st.markdown(f'<div class="breadcrumb">Research workspace / {menu}</div>',unsafe_allow_html=True)
st.title(menu)
st.caption('Analisis Hubungan GDP per Kapita dan Tingkat Kebahagiaan Negara Berdasarkan World Happiness Report 2026')
if not (ROOT/'dokumentasi/integration_success.txt').exists():
    st.warning('Output lama / integrasi belum tervalidasi. Jalankan run_project.py sebelum menggunakan hasil sebagai hasil final.')
clean = ROOT/'data/clean/happiness_gdp.csv'
excluded = ROOT/'data/clean/excluded_countries.csv'
results = ROOT/'output/analisis/korelasi.csv'
if not all(p.exists() for p in [clean, excluded, results]):
    st.error('Output belum tersedia. Jalankan run_project.py terlebih dahulu.')
    st.stop()
df = pd.read_csv(clean)
ex = pd.read_csv(excluded)
r = pd.read_csv(results)
x = 'GDP per capita PPP'; y = 'Happiness'; country = 'Country name'
main = r.loc[r.Method.eq('Spearman GDP')].iloc[0]
if not r['n'].eq(len(df)).all():
    st.error('Jumlah observasi tidak konsisten. Jalankan ulang pipeline.'); st.stop()
def validation_data():
    path = ROOT/'dokumentasi/validasi_scraping.csv'
    if not path.exists(): return None
    return pd.read_csv(path)

def validation_count(v):
    return int(v['valid'].astype(str).str.lower().eq('true').sum())

def download(path, label):
    st.download_button(label, path.read_bytes(), file_name=path.name, mime='text/csv' if path.suffix=='.csv' else 'text/plain', key=str(path), type='primary' if path==clean else 'secondary')
def chart(fig):
    fig.update_layout(template='plotly_dark' if mode=='Dark' else 'plotly_white', paper_bgcolor=palette['surface'], plot_bgcolor=palette['surface'], font=dict(family='Segoe UI, Arial',size=13,color=palette['text']), margin=dict(l=24,r=24,t=48,b=24), colorway=[palette['accent']], xaxis=dict(gridcolor=palette['border']), yaxis=dict(gridcolor=palette['border']))
    for trace in fig.data:
        if trace.type in ('bar','histogram'): trace.marker.color=palette['accent']
    st.plotly_chart(fig, use_container_width=True, theme=None, config={'displaylogo':False})
def scatter(log=False):
    fig = px.scatter(df, x=x, y=y, hover_name=country, hover_data=['Rank'], log_x=log, labels={x:'GDP per kapita PPP (int$ konstan 2021)', y:'Skor kebahagiaan'}, color=y, color_continuous_scale=['#9ABCEB','#155BD4'])
    fig.update_layout(coloraxis_showscale=False)
    chart(fig)
if menu == 'Overview':
    a,b,c,d = st.columns(4)
    a.metric('Negara WHR',len(df)+len(ex)); b.metric('Data valid',len(df)); c.metric('Cakupan',f'{len(df)/(len(df)+len(ex)):.2%}'); d.metric('Spearman',f'{main.coefficient:.4f}')
    st.subheader('Benarkah negara yang lebih kaya cenderung lebih bahagia?')
    scatter(True)
    st.caption('Sumbu GDP menggunakan skala logaritmik. Skor WHR tahun 2025; GDP rata-rata 2023–2025.')
    st.subheader('10 negara dengan skor tertinggi dalam sampel')
    st.dataframe(df.nlargest(10,y)[['Rank',country,y,x]], hide_index=True, use_container_width=True)
elif menu == 'Data Collection':
    st.subheader('Sumber dan metode pengumpulan')
    st.markdown('[World Happiness Report — Data Sharing](https://www.worldhappiness.report/data-sharing/) · scraping tautan HTML dengan Requests dan BeautifulSoup, kemudian unduh Excel.')
    st.markdown('[World Bank — GDP per capita PPP](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD) · unduhan CSV resmi, indikator NY.GDP.PCAP.PP.KD.')
    st.info('GDP PPP harga konstan 2021, rata-rata 2023–2025. Kolom kontribusi Explained by: Log GDP per capita tidak digunakan sebagai GDP aktual.')
    st.markdown('[Gallup — tabel HTML](https://www.gallup.com/analytics/349487/world-happiness-report.aspx) · ekstraksi baris dan validasi terhadap Excel resmi.')
    v = validation_data()
    evidence = ROOT/'dokumentasi/gallup_scraping.json'
    if evidence.exists():
        log_data = json.loads(evidence.read_text(encoding='utf-8'))
        if log_data.get('status') == 'success' and v is not None:
            a,b,c = st.columns(3)
            a.metric('Baris HTML', log_data['rows']); b.metric('Tervalidasi', validation_count(v)); c.metric('Ketidaksesuaian', len(v)-validation_count(v))
        with st.expander('Bukti scraping HTML Gallup'):
            st.json(log_data)
            html = ROOT/'dokumentasi/gallup_source.html'
            if html.exists(): download(html,'Unduh HTML sumber')
            csv = ROOT/'data/raw/happiness_scraping_html.csv'
            if csv.exists(): download(csv,'Unduh hasil scraping HTML')
    for name in ['scrape_happiness.py','scrape_tabel_happiness.py','validate_happiness.py','scrape_gdp.py']:
        with st.expander(name): st.code((ROOT/name).read_text(encoding='utf-8'), language='python')
    log = ROOT/'dokumentasi/log_scraping.txt'
    if log.exists():
        with st.expander('Bukti log scraping'): st.code(log.read_text(encoding='utf-8'))
    st.caption('Dashboard membaca hasil pipeline lokal; tidak mengunduh ulang data otomatis.')
elif menu == 'Data Cleaning':
    st.subheader('Penggabungan dan seleksi data')
    st.write('Filter WHR tahun 2025, samakan nama negara melalui alias eksplisit, gabungkan data GDP, lalu pertahankan observasi dengan GDP lengkap tiga tahun dan skor valid.')
    a,b,c = st.columns(3)
    a.metric('Data awal',len(df)+len(ex)); b.metric('Data akhir',len(df)); c.metric('Dikeluarkan',len(ex))
    raw = ROOT/'data/raw/WHR26_Data_Figure_2.1.xlsx'
    with st.expander('Data mentah WHR'): st.dataframe(pd.read_excel(raw), use_container_width=True)
    with st.expander('Data mentah GDP'): st.dataframe(pd.read_csv(ROOT/'data/raw/worldbank_gdp_2023_2025.csv'), use_container_width=True)
    v=ROOT/'dokumentasi/validasi_scraping.csv'
    if v.exists():
        vd=pd.read_csv(v); st.write(f'Validasi HTML: {validation_count(vd)} cocok dari {len(vd)} baris'); st.dataframe(vd); download(v,'Unduh validasi')
    q = st.text_input('Cari negara')
    st.dataframe(df[df[country].str.contains(q,case=False,regex=False)], hide_index=True, use_container_width=True)
    download(clean,'Unduh dataset bersih')
    st.subheader('Negara yang dikeluarkan'); st.dataframe(ex, hide_index=True, use_container_width=True); download(excluded,'Unduh data eksklusi')
elif menu == 'Exploratory Data Analysis':
    st.subheader('Statistik deskriptif')
    p = ROOT/'output/analisis/deskriptif.csv'; st.dataframe(pd.read_csv(p,index_col=0),use_container_width=True); download(p,'Unduh statistik deskriptif')
    a,b=st.columns(2)
    with a: chart(px.histogram(df,x=x,nbins=20,title='Distribusi GDP per kapita'))
    with b: chart(px.histogram(df,x=y,nbins=20,title='Distribusi kebahagiaan'))
    scatter(st.checkbox('Gunakan skala log GDP',value=True))
    with st.expander('Grafik asli hasil pipeline'):
        for p in sorted((ROOT/'output/visualisasi').glob('*.png')): st.image(str(p),caption=p.stem)
elif menu == 'Statistical Analysis':
    st.subheader('Korelasi dan uji hipotesis')
    st.write('H₀: korelasi populasi = 0. H₁: korelasi populasi ≠ 0. Uji dua arah, α = 0,05.')
    st.dataframe(r,hide_index=True,use_container_width=True,column_config={'coefficient':st.column_config.NumberColumn(format='%.4f'),'p_value':st.column_config.NumberColumn(format='%.3e')})
    chart(px.bar(r,x='Method',y='coefficient',range_y=[-1,1],text_auto='.4f'))
    st.write('Spearman mengukur hubungan monoton berdasarkan peringkat; Pearson mengukur hubungan linear. Pearson log GDP menggunakan transformasi logaritmik.')
    st.write(f"Spearman: ρ = {main.coefficient:.4f}, p = {main.p_value:.3e}. {'H₀ ditolak' if main.p_value<.05 else 'H₀ tidak ditolak'}.")
    st.write('Koefisien positif menunjukkan kecenderungan hubungan searah, bukan persentase pengaruh. P-value di bawah 0,05 mendukung penolakan H₀; korelasi tidak membuktikan sebab-akibat.')
    download(results,'Unduh hasil korelasi')
else:
    st.subheader('Kesimpulan penelitian')
    direction = 'positif' if main.coefficient>0 else 'negatif' if main.coefficient<0 else 'nol'
    st.write(f'Pada {len(df)} negara dengan data lengkap, korelasi Spearman bernilai {main.coefficient:.4f} ({direction}), dengan p = {main.p_value:.3e}.')
    if main.coefficient>0 and main.p_value<.05: st.success('Negara dengan GDP per kapita lebih tinggi cenderung memiliki skor kebahagiaan lebih tinggi.')
    st.warning('Korelasi tidak membuktikan sebab-akibat. Analisis eksploratif mengasumsikan observasi independen; faktor sosial dan lainnya tidak dikendalikan.')
    st.write(f'{len(ex)} negara dikeluarkan karena data GDP tidak lengkap atau tidak tersedia. Hasil terbatas pada sampel yang dianalisis.')
    st.write('Bidang profesi terkait: Data Analyst — mengumpulkan, membersihkan, menganalisis, dan menyampaikan temuan berbasis data.')
    download(ROOT/'output/analisis/hasil.txt','Unduh kesimpulan statistik')
