"""Counts the number of SNPs in the CNN input file and prints it to the console.

The file is hardcoded. The user can change the file name to match theirs.
"""


import pandas as pd

print("Sunflower")
df = pd.read_csv("sunflowerInput.txt", sep="\t", header=0)
num_columns = df.shape[1]
num_snps = num_columns - 4  # Subtract the columns folds, norm_phe, strain and phenotype
print(f"SNP count = {num_snps}")
