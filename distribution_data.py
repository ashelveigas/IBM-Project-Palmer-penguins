import pandas as pd
import numpy as np
import json

df = pd.read_csv('Penguindata.csv', encoding='utf-8-sig')
df.columns = df.columns.str.strip()
df['Sex'] = df['Sex'].replace('.', np.nan)

num_cols = [
    'Culmen Length (mm)',
    'Culmen Depth (mm)',
    'Flipper Length (mm)',
    'Body Mass (g)',
    'Delta 15 N (o/oo)',
    'Delta 13 C (o/oo)',
]

cat_cols = ['Species','Island','Sex','Clutch Completion','studyName']

out = {}

# ── Histograms (10 bins each) ─────────────────────────────────────────────
hists = {}
for col in num_cols:
    s = df[col].dropna()
    counts, edges = np.histogram(s, bins=10)
    # bin labels: midpoint of each bin
    mids = [round((edges[i]+edges[i+1])/2, 2) for i in range(len(counts))]
    labels = [f"{edges[i]:.1f}–{edges[i+1]:.1f}" for i in range(len(counts))]
    hists[col] = {
        'labels': labels,
        'mids':   mids,
        'counts': counts.tolist(),
        'edges':  [round(e,2) for e in edges.tolist()]
    }
    print(f"\n{col}:")
    for lb, c in zip(labels, counts):
        print(f"  {lb}: {c}")

out['histograms'] = hists

# ── Boxplot stats ─────────────────────────────────────────────────────────
boxes = {}
for col in num_cols:
    s = df[col].dropna().sort_values()
    def q(p): 
        i = (p/100)*(len(s)-1); lo=int(i); hi=min(lo+1,len(s)-1)
        return round(float(s.iloc[lo])+(float(s.iloc[hi])-float(s.iloc[lo]))*(i-lo), 2)
    boxes[col] = {
        'min': round(float(s.min()),2),
        'q1':  q(25),
        'med': q(50),
        'q3':  q(75),
        'max': round(float(s.max()),2),
        'mean': round(float(s.mean()),2),
        'std':  round(float(s.std()),2),
        'skew': round(float(s.skew()),3),
        'n':    int(s.count())
    }
print("\n\n=== BOX STATS ===")
for col, v in boxes.items():
    print(f"{col}: {v}")

out['boxstats'] = boxes

# ── Categorical frequencies ───────────────────────────────────────────────
cats = {}
for col in cat_cols:
    vc = df[col].value_counts(dropna=False)
    # shorten species names
    if col == 'Species':
        vc.index = vc.index.str.replace(r' \(.*\)','',regex=True).str.replace('Penguin','',case=False).str.replace('penguin','').str.strip()
    cats[col] = {'labels': [str(k) for k in vc.index], 'values': vc.values.tolist()}

print("\n\n=== CATEGORICALS ===")
for col, v in cats.items():
    print(f"{col}: {list(zip(v['labels'],v['values']))}")

out['categoricals'] = cats

with open('distribution_data.json','w') as f:
    json.dump(out, f, indent=2)
print("\n✅ distribution_data.json written")
