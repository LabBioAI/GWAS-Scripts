#!/bin/bash
#SBATCH --account=<accountName>

module load python/3.10
source ENV/bin/activate
cd HEIGHT
python3 height.py