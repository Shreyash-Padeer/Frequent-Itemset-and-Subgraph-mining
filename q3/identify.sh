#!/bin/bash

eval "$(conda shell.bash hook)"
conda activate JimBeamEnv

if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <path_train_graphs> <path_train_labels> <path_discriminative_subgraphs>"
  exit 1
fi

path_train_graphs=$1
path_train_labels=$2
path_discriminative_subgraphs=$3
path_inter_store="store"

num_graphs=$(python3 convert.py "$path_train_graphs" "$path_inter_store")
./gspan -m 1 -s 0.17 -f "$path_inter_store" -o -i
python3 filter_by_size.py "$path_inter_store.fp"
python3 generate_binaryMatrix.py "$path_inter_store.fp" "$num_graphs"
python3 feature_selection.py "$path_train_labels"
python3 filter_graphs.py "$path_inter_store.fp" "$path_discriminative_subgraphs"