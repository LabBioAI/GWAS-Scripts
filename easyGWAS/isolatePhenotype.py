"""If the phenotype file has multiple phenotypes, this program will create a new file and isolate a specific trait by name.

Requirements:
- .fam file
- phenotype file
- phenotype name to isolate
- name of the output file

Returns: output file with FID, IID and phenotypes.
"""

import sys
import pandas as pd

if len(sys.argv) != 5:
    print("Usage: python isolatePhenotype.py <fam_file> <pheno_file> <phenotype_name> <output_file>")
    sys.exit(1)

fam_file = sys.argv[1]
pheno_file = sys.argv[2]
phenotype_name = sys.argv[3]
output_file = sys.argv[4]

# 1. Read .fam file (FID, IID only)
fam_df = pd.read_csv(fam_file, sep=r"\s+", header=None, usecols=[0, 1], names=["FID", "IID"])

# 2. Read phenotype file
pheno_df = pd.read_csv(pheno_file, sep=r"\s+")

# 3. Ensure phenotype column exists
if phenotype_name not in pheno_df.columns:
    raise ValueError(f"Phenotype '{phenotype_name}' not found in {pheno_file}. "
                     f"Available columns: {list(pheno_df.columns)}")

# 4. Merge to preserve fam order
merged = fam_df.merge(pheno_df[["FID", "IID", phenotype_name]], on=["FID", "IID"], how="left")

# 5. Clean invalid/missing phenotypes
invalid_vals = ["nan", "NaN", "NA", ".", None, pd.NA]
merged[phenotype_name] = merged[phenotype_name].replace(invalid_vals, -9)
merged[phenotype_name] = merged[phenotype_name].apply(lambda x: -9 if pd.isna(x) else x)

# 6. Save with header
merged.to_csv(output_file, sep=" ", index=False, header=True)

print(f"✅ Cleaned phenotype file saved to {output_file}")