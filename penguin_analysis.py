import pandas as pd
import numpy as np
import json

# ── 1. LOAD ──────────────────────────────────────────────────────────────────
df = pd.read_csv('Penguindata.csv', encoding='utf-8-sig')

# Strip whitespace from column names
df.columns = df.columns.str.strip()

# Short species labels
df['Species_Short'] = (df['Species']
    .str.replace('Penguin', '', case=False)
    .str.replace(r'\(.*?\)', '', regex=True)
    .str.strip())

print("=== COLUMNS ===")
print(df.columns.tolist())
print(f"\nShape: {df.shape}")

# ── 2. DATA TYPES & MISSING VALUES ───────────────────────────────────────────
print("\n=== DATA TYPES ===")
print(df.dtypes)

print("\n=== MISSING VALUES ===")
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_df = pd.DataFrame({'Missing': missing, 'Pct(%)': missing_pct})
print(missing_df[missing_df['Missing'] > 0])

# ── 3. BASIC STATISTICS ──────────────────────────────────────────────────────
numeric_cols = ['Culmen Length (mm)', 'Culmen Depth (mm)',
                'Flipper Length (mm)', 'Body Mass (g)',
                'Delta 15 N (o/oo)', 'Delta 13 C (o/oo)']

print("\n=== DESCRIPTIVE STATISTICS ===")
stats = df[numeric_cols].describe().round(2)
print(stats)

# ── 4. SPECIES COUNTS ────────────────────────────────────────────────────────
species_counts = df['Species_Short'].value_counts()
print("\n=== SPECIES COUNTS ===")
print(species_counts)

# ── 5. ISLAND DISTRIBUTION ───────────────────────────────────────────────────
island_counts = df['Island'].value_counts()
print("\n=== ISLAND DISTRIBUTION ===")
print(island_counts)

# ── 6. SEX DISTRIBUTION ──────────────────────────────────────────────────────
sex_counts = df['Sex'].value_counts()
print("\n=== SEX DISTRIBUTION ===")
print(sex_counts)

# ── 7. PER-SPECIES STATS (mean of key measurements) ─────────────────────────
species_stats = df.groupby('Species_Short')[numeric_cols].mean().round(2)
print("\n=== MEAN MEASUREMENTS BY SPECIES ===")
print(species_stats)

# ── 8. PER-SEX STATS ─────────────────────────────────────────────────────────
sex_stats = df[df['Sex'].isin(['MALE','FEMALE'])].groupby('Sex')[numeric_cols].mean().round(2)
print("\n=== MEAN MEASUREMENTS BY SEX ===")
print(sex_stats)

# ── 9. CORRELATION MATRIX ────────────────────────────────────────────────────
corr = df[numeric_cols].corr().round(3)
print("\n=== CORRELATION MATRIX ===")
print(corr)

# ── 10. EXPORT JSON FOR HTML CHARTS ──────────────────────────────────────────

results = {}

# A. Species counts
results['species_counts'] = {
    'labels': species_counts.index.tolist(),
    'values': species_counts.values.tolist()
}

# B. Island distribution
results['island_counts'] = {
    'labels': island_counts.index.tolist(),
    'values': island_counts.values.tolist()
}

# C. Sex distribution
results['sex_counts'] = {
    'labels': sex_counts.index.tolist(),
    'values': sex_counts.values.tolist()
}

# D. Per-species mean measurements
results['species_means'] = species_stats.to_dict()

# E. Per-species body mass boxplot data (for each species)
boxplot_data = {}
for sp, grp in df.groupby('Species_Short'):
    vals = grp['Body Mass (g)'].dropna().tolist()
    boxplot_data[sp] = vals
results['body_mass_by_species'] = boxplot_data

# F. Per-species flipper length boxplot data
flip_data = {}
for sp, grp in df.groupby('Species_Short'):
    vals = grp['Flipper Length (mm)'].dropna().tolist()
    flip_data[sp] = vals
results['flipper_by_species'] = flip_data

# G. Culmen scatter data (Culmen Length vs Culmen Depth) by species
scatter_data = {}
for sp, grp in df.groupby('Species_Short'):
    sub = grp[['Culmen Length (mm)', 'Culmen Depth (mm)']].dropna()
    scatter_data[sp] = {
        'x': sub['Culmen Length (mm)'].tolist(),
        'y': sub['Culmen Depth (mm)'].tolist()
    }
results['culmen_scatter'] = scatter_data

# H. Body mass vs flipper length scatter by species
bf_data = {}
for sp, grp in df.groupby('Species_Short'):
    sub = grp[['Body Mass (g)', 'Flipper Length (mm)']].dropna()
    bf_data[sp] = {
        'x': sub['Body Mass (g)'].tolist(),
        'y': sub['Flipper Length (mm)'].tolist()
    }
results['mass_flipper_scatter'] = bf_data

# I. Descriptive stats table
desc = {}
for col in numeric_cols:
    s = df[col].dropna()
    desc[col] = {
        'count': int(s.count()),
        'mean': round(float(s.mean()), 2),
        'std':  round(float(s.std()), 2),
        'min':  round(float(s.min()), 2),
        'q1':   round(float(s.quantile(0.25)), 2),
        'median': round(float(s.median()), 2),
        'q3':   round(float(s.quantile(0.75)), 2),
        'max':  round(float(s.max()), 2)
    }
results['descriptive_stats'] = desc

# J. Missing values
mv = {}
for col in df.columns:
    n = int(df[col].isnull().sum())
    if n > 0:
        mv[col] = {'missing': n, 'pct': round(n/len(df)*100, 1)}
results['missing_values'] = mv
results['total_rows'] = int(len(df))
results['total_cols'] = int(len(df.columns))

# K. Species+Island heatmap count
si = df.groupby(['Species_Short','Island']).size().reset_index(name='count')
results['species_island'] = si.to_dict(orient='records')

# L. Male vs Female per species body mass
mf_sp = {}
for sp, grp in df.groupby('Species_Short'):
    males   = grp[grp['Sex']=='MALE']['Body Mass (g)'].dropna().tolist()
    females = grp[grp['Sex']=='FEMALE']['Body Mass (g)'].dropna().tolist()
    mf_sp[sp] = {'MALE': males, 'FEMALE': females}
results['mass_by_sex_species'] = mf_sp

# M. Per-species avg measurements for radar chart
radar_metrics = ['Culmen Length (mm)', 'Culmen Depth (mm)',
                 'Flipper Length (mm)']
radar = {}
for sp, grp in df.groupby('Species_Short'):
    radar[sp] = {m: round(float(grp[m].mean()), 2) for m in radar_metrics}
results['radar_data'] = radar

# Save JSON
with open('analysis_results.json', 'w') as f:
    json.dump(results, f, indent=2)

print("\n✅ analysis_results.json written successfully")
print(f"Keys: {list(results.keys())}")
