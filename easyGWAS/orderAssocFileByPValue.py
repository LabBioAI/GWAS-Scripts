"""
A program to sort the .qassoc file generated from PLINK by smallest to largest p-value.
"""

import pandas as pd

input_file = "sunflowerRun11.qassoc"
output_file = "sortedSunflowerAssocRun11.txt"

# 1. Read the file
df = pd.read_csv(input_file, sep=r"\s+", na_values=["NA"])

# 2. Sort by p-value (smallest to largest), keeping NA rows at the bottom
df_sorted = df.sort_values(by="P", ascending=True, na_position="last")

# 3. Save to output file
df_sorted.to_csv(output_file, sep="\t", index=False)

print(f"✅ Sorted by P-value and saved to {output_file}")
