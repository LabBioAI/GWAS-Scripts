"""Cleans the PED file from easyGWAS by filtering out all the characters that aren't A, C, G or T and replacing them with a 0. Creates a new .ped
file that only contains A, C, G, T and 0 for the SNP values.

The input and output file names are hardcoded. The user can change them to fit their own setup.
"""

inputFile = "sunflower.ped"
outputFile = "cleaned_sunflowerPED.ped"

def clean_ped_file(input_path, output_path):
    valid_alleles = {'A', 'C', 'G', 'T'}

    with open(input_path, 'r') as infile, open(output_path, 'w') as outfile:
        for line in infile:
            parts = line.strip().split()
            metadata = parts[:6]
            genotype_data = parts[6:]

            # Replace invalid alleles with '0'
            cleaned_genotypes = [
                allele if allele in valid_alleles else '0'
                for allele in genotype_data
            ]

            # Combine metadata + cleaned genotypes
            cleaned_line = metadata + cleaned_genotypes
            outfile.write(" ".join(cleaned_line) + "\n")

# Usage
clean_ped_file(inputFile, outputFile)
