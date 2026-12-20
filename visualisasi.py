from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
out=root/'output/visualisasi'; out.mkdir(parents=True,exist_ok=True)
df=pd.read_csv(root/'data/clean/happiness_gdp.csv')
for col,name in [('Happiness','distribusi_kebahagiaan'),('GDP per capita PPP','distribusi_gdp')]:
    fig,ax=plt.subplots(); ax.hist(df[col],bins=15,edgecolor='black'); ax.set(xlabel=col,ylabel='Jumlah negara',title=name.replace('_',' ').title()); fig.tight_layout(); fig.savefig(out/(name+'.png'),dpi=180); plt.close(fig)
for scale in ['linear','log']:
    fig,ax=plt.subplots(); ax.scatter(df['GDP per capita PPP'],df['Happiness'],alpha=.7); ax.set(xscale=scale,xlabel='GDP per capita PPP (constant 2021 international $)',ylabel='Life evaluation',title='GDP dan kebahagiaan (2023–2025)'); fig.tight_layout(); fig.savefig(out/f'scatter_{scale}.png',dpi=180); plt.close(fig)
