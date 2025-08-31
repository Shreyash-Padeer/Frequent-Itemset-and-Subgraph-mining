#!/bin/bash

if [ "$#" -ne 4 ]; then
  echo "Usage: $0 <path_apriori_executable> <path_fp_executable> <path_dataset> <path_out>"
  exit 1
fi
apriori_file=$1
fp_file=$2 
apriori_executable=$(realpath "$apriori_file")
fp_executable=$(realpath "$fp_file")
path_dataset=$3
path_out=$4

mkdir -p "$path_out"

csv_file="$path_out/results.csv"
save_plot="$path_out/plot.png" 
echo "support,Algo,Time Taken(s)" > "$csv_file"

support_values=(5 10 25 50 90)

# Loop through support values
for support in "${support_values[@]}"; do
  start_time=$(date +%s.%N)  
  timeout 1h "$apriori_executable" -s$support "$path_dataset" "$path_out/ap$support"
  exit_code=$?
  end_time=$(date +%s.%N)
  time_taken=$(echo "$end_time - $start_time" | bc)

  if [ $exit_code -eq 124 ] || [ ! -f "$path_out/ap$support" ]; then
    touch "$path_out/ap$support"
    $time_taken = 3600
  fi

  echo "$support,ap,$time_taken" >> "$csv_file"

  start_time=$(date +%s.%N)
  timeout 1h "$fp_executable" -s$support "$path_dataset" "$path_out/fp$support"
  exit_code=$?
  fp_end_time=$(date +%s.%N)
  fp_time=$(echo "$fp_end_time - $start_time" | bc)

  if [ $exit_code -eq 124 ] || [ ! -f "$path_out/fp$support" ]; then
    touch "$path_out/fp$support"
    $fp_time = 3600
  fi

  # Append FP-Growth time to CSV file
  echo "$support,fp,$fp_time" >> "$csv_file"
done

python3 plot.py $csv_file $save_plot 

echo "Execution completed. Results saved in $path_out."