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

short = ['Culmen L','Culmen D','Flipper L','Body Mass','Δ15N','Δ13C']

# ── 1. Full Pearson Correlation Matrix ───────────────────────────────────────
corr = df[num_cols].corr(method='pearson').round(3)
print("=== PEARSON CORRELATION MATRIX ===")
print(corr.to_string())

# ── 2. All pairwise r values ──────────────────────────────────────────────────
pairs = []
for i in range(len(num_cols)):
    for j in range(i+1, len(num_cols)):
        c1, c2 = num_cols[i], num_cols[j]
        sub = df[[c1,c2]].dropna()
        r = sub[c1].corr(sub[c2])
        pairs.append({'c1':c1,'c2':c2,'s1':short[i],'s2':short[j],
                      'r':round(r,4),'r2':round(r**2,4),'n':len(sub)})

pairs_sorted = sorted(pairs, key=lambda x: abs(x['r']), reverse=True)
print("\n=== PAIRWISE CORRELATIONS (sorted by |r|) ===")
for p in pairs_sorted:
    strength = 'Strong' if abs(p['r'])>=0.7 else 'Moderate' if abs(p['r'])>=0.4 else 'Weak'
    direction = 'positive' if p['r']>0 else 'negative'
    print(f"  {p['s1']} vs {p['s2']}: r={p['r']:.4f}  R²={p['r2']:.4f}  n={p['n']}  [{strength} {direction}]")

# ── 3. Per-species correlations ───────────────────────────────────────────────
print("\n=== PER-SPECIES CORRELATIONS (Flipper vs Body Mass) ===")
df['Species_Short'] = df['Species'].str.replace(r'\(.*\)','',regex=True).str.replace('Penguin','',case=False).str.replace('penguin','').str.strip()
for sp, grp in df.groupby('Species_Short'):
    sub = grp[['Flipper Length (mm)','Body Mass (g)']].dropna()
    r = sub['Flipper Length (mm)'].corr(sub['Body Mass (g)'])
    print(f"  {sp}: r={r:.4f} (n={len(sub)})")

print("\n=== PER-SPECIES CORRELATIONS (Culmen Length vs Culmen Depth) ===")
for sp, grp in df.groupby('Species_Short'):
    sub = grp[['Culmen Length (mm)','Culmen Depth (mm)']].dropna()
    r = sub['Culmen Length (mm)'].corr(sub['Culmen Depth (mm)'])
    print(f"  {sp}: r={r:.4f} (n={len(sub)})")

# ── 4. Matrix as list of lists for heatmap ────────────────────────────────────
mat = corr.values.tolist()
print("\n=== MATRIX VALUES ===")
for row in mat:
    print([round(v,3) for v in row])

# ── 5. Scatter data for top 3 pairs ──────────────────────────────────────────
print("\n=== TOP PAIRS ===")
for p in pairs_sorted[:3]:
    print(f"{p['c1']} vs {p['c2']}: r={p['r']}")
