#!/bin/bash
if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <path_graphs> <path_discriminative_subgraphs> <path_features>"
  exit 1
fi

eval "$(conda shell.bash hook)"
conda activate JimBeamEnv

path_graphs=$1
path_discriminative_subgraphs=$2
path_features=$3

python3 generateBinary.py "$path_graphs" "$path_discriminative_subgraphs" "$path_features"