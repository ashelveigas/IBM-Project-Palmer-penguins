import pandas as pd
import numpy as np
import json

df = pd.read_csv('Penguindata.csv', encoding='utf-8-sig')
df.columns = df.columns.str.strip()

print("=" * 60)
print("1. SHAPE")
print(f"   Rows: {len(df)}, Columns: {len(df.columns)}")

print("\n2. COLUMN NAMES (raw)")
for c in df.columns:
    print(f"   '{c}'")

print("\n3. DTYPES")
print(df.dtypes.to_string())

print("\n4. MISSING VALUES")
mv = df.isnull().sum()
mv_pct = (mv / len(df) * 100).round(2)
for col in df.columns:
    n = mv[col]
    print(f"   {col:35s}: {n:3d}  ({mv_pct[col]:.1f}%)")

print("\n5. DUPLICATES")
dups = df.duplicated().sum()
print(f"   Full-row duplicates: {dups}")

print("\n6. UNIQUE COUNTS (categorical/text cols)")
for col in ['studyName','Species','Region','Island','Stage','Clutch Completion','Sex']:
    vals = df[col].dropna().unique().tolist()
    print(f"   {col}: {df[col].nunique(dropna=False)} unique → {vals}")

print("\n7. NUMERIC RANGES + OUTLIER CHECK (IQR)")
num_cols = ['Culmen Length (mm)','Culmen Depth (mm)',
            'Flipper Length (mm)','Body Mass (g)',
            'Delta 15 N (o/oo)','Delta 13 C (o/oo)']
for col in num_cols:
    s = df[col].dropna()
    Q1, Q3 = s.quantile(0.25), s.quantile(0.75)
    IQR = Q3 - Q1
    low, high = Q1 - 1.5*IQR, Q3 + 1.5*IQR
    outliers = s[(s < low) | (s > high)]
    print(f"   {col}")
    print(f"     min={s.min():.2f}  max={s.max():.2f}  mean={s.mean():.2f}  std={s.std():.2f}")
    print(f"     IQR fences: [{low:.2f}, {high:.2f}]  |  outliers: {len(outliers)}")
    if len(outliers) > 0:
        print(f"     Outlier values: {outliers.values.tolist()}")

print("\n8. SEX COLUMN — dirty values")
print(df['Sex'].value_counts(dropna=False).to_string())

print("\n9. SAMPLE NUMBER — reset per species?")
for sp, grp in df.groupby('Species'):
    print(f"   {sp}: Sample # range {grp['Sample Number'].min()} – {grp['Sample Number'].max()}")

print("\n10. LATITUDE / LONGITUDE — expected values")
print(df[['Island','Latitude ','Longitude']].drop_duplicates().to_string() if 'Latitude ' in df.columns else "")
# handle trailing space
lat_col = [c for c in df.columns if 'Latitude' in c][0]
lon_col = [c for c in df.columns if 'Longitude' in c][0]
print(df[[lat_col, lon_col,'Island']].drop_duplicates().to_string())

print("\n11. DATE EGG — format check")
date_col = 'Date Egg'
print(df[date_col].value_counts().head(10).to_string())
# Try parse
try:
    parsed = pd.to_datetime(df[date_col], format='%m/%d/%y', errors='coerce')
    n_bad = parsed.isnull().sum() - df[date_col].isnull().sum()
    print(f"   Unparseable date values: {n_bad}")
except:
    pass

print("\n12. STAGE — unique values")
print(df['Stage'].value_counts(dropna=False).to_string())

print("\n13. REGION — unique values")
print(df['Region'].value_counts(dropna=False).to_string())

print("\n14. COMMENTS — non-null categories")
print(df['Comments'].value_counts(dropna=True).head(15).to_string())

# ── BUILD CLEANED DATAFRAME ───────────────────────────────────────────
issues = []

# Issue 1: Sex has '.' dirty value
bad_sex = df[df['Sex'] == '.']
if len(bad_sex) > 0:
    issues.append({
        'issue': 'Dirty Sex value (".")',
        'column': 'Sex',
        'before': f'{len(bad_sex)} row(s) with value "." — not a valid sex label',
        'action': 'Replace "." with NaN (treat as unknown/missing)',
        'after': f'Sex column now has only MALE, FEMALE, or NaN',
        'rows_affected': len(bad_sex)
    })

# Issue 2: Missing numerics (flag only, no imputation)
for col in num_cols:
    n = df[col].isnull().sum()
    if n > 0:
        issues.append({
            'issue': f'Missing values in {col}',
            'column': col,
            'before': f'{n} null values ({n/len(df)*100:.1f}%)',
            'action': 'Retained as NaN — excluded row-wise per analysis (dropna strategy)',
            'after': f'No imputation applied; {len(df)-n} valid rows available',
            'rows_affected': n
        })

# Issue 3: Missing Sex (beyond the dot)
n_sex_null = df['Sex'].isnull().sum()
issues.append({
    'issue': 'Missing Sex values',
    'column': 'Sex',
    'before': f'{n_sex_null} null values + 1 dirty "." value',
    'action': '"." replaced with NaN; all unknowns retained as NaN',
    'after': f'{len(df) - n_sex_null - len(bad_sex)} rows have valid Sex; {n_sex_null + len(bad_sex)} are NaN',
    'rows_affected': n_sex_null + len(bad_sex)
})

# Issue 4: Strip column names (trailing spaces)
cols_with_spaces = [c for c in df.columns if c != c.strip()]
if cols_with_spaces:
    issues.append({
        'issue': 'Column names with leading/trailing whitespace',
        'column': ', '.join(cols_with_spaces),
        'before': f'{len(cols_with_spaces)} column(s) had whitespace: {cols_with_spaces}',
        'action': 'Applied .str.strip() to all column names',
        'after': 'All column names are clean with no whitespace',
        'rows_affected': 0
    })

# Issue 5: BOM character in first column name
if df.columns[0].startswith('\ufeff') or df.columns[0].startswith('ï»¿'):
    issues.append({
        'issue': 'BOM (Byte Order Mark) in first column name',
        'column': df.columns[0],
        'before': f'First column encoded as "{df.columns[0]}" with BOM prefix',
        'action': 'Read CSV with encoding="utf-8-sig" to strip BOM automatically',
        'after': 'Column name reads cleanly as "studyName"',
        'rows_affected': 0
    })

# Check no duplicates
print(f"\n15. FINAL duplicate check: {df.duplicated().sum()} duplicates")

# ── APPLY ACTUAL CLEANING STEPS ──────────────────────────────────────
df_clean = df.copy()
# 1. Strip column names
df_clean.columns = df_clean.columns.str.strip()
# 2. Fix Sex dirty value
before_sex = df_clean['Sex'].value_counts(dropna=False).to_dict()
df_clean['Sex'] = df_clean['Sex'].replace('.', np.nan)
after_sex  = df_clean['Sex'].value_counts(dropna=False).to_dict()
print(f"\n16. Sex before cleaning: {before_sex}")
print(f"    Sex after  cleaning: {after_sex}")

# Summary
print(f"\n17. CLEANING SUMMARY")
print(f"    Issues found: {len(issues)}")
for i, iss in enumerate(issues, 1):
    print(f"    {i}. {iss['issue']} | rows affected: {iss['rows_affected']}")

# Save results
result = {
    'shape_before': [int(len(df)), int(len(df.columns))],
    'duplicates': int(dups),
    'issues': issues,
    'sex_before': {str(k): int(v) for k,v in before_sex.items()},
    'sex_after':  {str(k): int(v) for k,v in after_sex.items()},
    'missing_summary': {c: {'count': int(df[c].isnull().sum()),
                             'pct': round(float(df[c].isnull().sum()/len(df)*100),2)}
                        for c in df.columns if df[c].isnull().sum() > 0}
}
with open('cleaning_results.json','w') as f:
    json.dump(result, f, indent=2)
print("\n✅ cleaning_results.json written")
