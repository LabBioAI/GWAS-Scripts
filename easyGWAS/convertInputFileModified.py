"""A modified script to convert the easyGWAS files (and some PLINK files) to a format suitable for the CNN.
This is modified to exclude SNPs with missing phenotype values.

Requirements:
- .vcf file
- .pheno file with 1 or more phenotypes

Returns: An output file suitable for the CNN. 
"""

import pandas as pd

# === File paths ===
vcf_file = "arabidopsisCreateFiles.vcf"
pheno_file = "PhenotypeFiles/arabidopsisS16.pheno"
output_file = "OutputFiles/arabidopsisS16Output.txt"

# === Load phenotype data ===
phenotypeToTest = "Silique_16"

# === If phenotype file has a symbol to represent an Invalid Value, set it here.
# Any row with an invalid phenotype will be excluded. It is currently set to -9 ===
#invalidPhenotypeValue = -9.0

pheno_df = pd.read_csv(pheno_file, sep=r"\s+|,", engine="python")
pheno_df = pheno_df[["FID", "IID", phenotypeToTest]]

# Match VCF sample IDs like PET0431_PET0431
pheno_dict = dict(zip(pheno_df["IID"].astype(str), pheno_df[phenotypeToTest]))

# === Extract sample IDs and SNP IDs from VCF header ===
sample_ids = []
snp_ids = []
with open(vcf_file) as f:
    for line in f:
        if line.startswith("##"):
            continue
        elif line.startswith("#CHROM"):
            parts = line.strip().split()
            sample_ids = parts[9:]
            break

# === Initialize matrix ===
genotype_matrix = {sid: [] for sid in sample_ids}

# === Parse genotype data ===
print("Parsing VCF genotypes...")
snp_limit = 2000000
snp_count = 0

with open(vcf_file) as f:
    for line in f:
        if line.startswith("#"):
            continue
        if snp_count >= snp_limit:
            break
        parts = line.strip().split()
        snp_id = parts[2] if parts[2] != '.' else f"{parts[0]}:{parts[1]}"
        snp_ids.append(snp_id)
        genotypes = parts[9:]

        for sid, gt in zip(sample_ids, genotypes):
            gt_val = gt.split(":")[0]
            if gt_val == "0/0":
                genotype_matrix[sid].append(0)
            elif gt_val == "1/1":
                genotype_matrix[sid].append(2)
            elif gt_val in {"0/1", "1/0"}:
                genotype_matrix[sid].append(1)
            elif gt_val == "./.":
                genotype_matrix[sid].append(-1)
            else:
                genotype_matrix[sid].append(-1)
        snp_count += 1

# === Build final data matrix ===
rows = []
fold_counter = 1
max_rows = 1310  # Only include first __ data rows 
print("Constructing " + str(max_rows) + "rows...")

for vcf_id in sample_ids:
    sample_key = vcf_id.split("_")[0]  # take just the first part like '21' from '21_21'
    if sample_key not in pheno_dict:
        print(f"Missing phenotype for: {sample_key} (from {vcf_id})")
        continue

    if pheno_dict[sample_key] == -9: # Currently, if there is a value of -9, it is a missing value and should be skipped
        print(f"Invalid phenotype value for: {sample_key} (from {vcf_id}). Skipping this row...")
        continue
    
    fold = fold_counter
    norm_phe = protein = pheno_dict[sample_key]
    fold_counter = 1 if fold_counter == 10 else fold_counter + 1

    snp_row = genotype_matrix[vcf_id]
    if len(snp_row) != len(snp_ids):
        print(f"SNP mismatch for {vcf_id}: {len(snp_row)} vs {len(snp_ids)}")
        continue

    row = [fold, norm_phe, vcf_id, protein] + snp_row
    rows.append(row)

    if len(rows) >= max_rows:
        break

# === Output to file ===
print("Saving to file...")
columns = ["folds", "norm_phe", "strain", phenotypeToTest] + snp_ids
df = pd.DataFrame(rows, columns=columns)
df.to_csv(output_file, sep="\t", index=False)
print(f"✅ Done! Saved {len(df)} rows to {output_file}")