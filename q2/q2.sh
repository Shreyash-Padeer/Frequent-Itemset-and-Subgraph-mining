#!/bin/bash

if [ "$#" -ne 5 ]; then
  echo "Usage: $0 <path_gspan_executable> <path_fsg_executable> <path_gaston_executable> <path_dataset> <path_out>"
  exit 1
fi

gspan_file=$1
fsg_file=$2
gaston_file=$3
path_gspan_executable=$(realpath "$gspan_file")
path_fsg_executable=$(realpath "$fsg_file")
path_gaston_executable=$(realpath "$gaston_file")
path_dataset=$4
path_out=$5

mkdir -p "$path_out"

csv_file="$path_out/results.csv"
save_plot="$path_out/plot.png"
echo "support,Algo,Time Taken(s)" > "$csv_file"

# Change the data format
file_prefix="${path_dataset%.*}"  # Removes the extension
path_formatted_dataset_fsg="${file_prefix}_fsg.txt"
echo $path_dataset
echo $path_formatted_dataset_fsg 
python3 convert_fsg.py "$path_dataset" "$path_formatted_dataset_fsg"

path_formatted_dataset_gspan="${file_prefix}_gspan.txt"
python3 convert_gspan.py "$path_dataset" "$path_formatted_dataset_gspan"

path_formatted_dataset_gaston="${file_prefix}_gaston.txt"
total_transactions=$(python3 convert_gaston.py "$path_dataset" "$path_formatted_dataset_gaston")

# Define support values
support_values=(5 10 25 50 95)

# Loop through support values
for support in "${support_values[@]}"; do
  start_time=$(date +%s.%N)
  echo $(awk "BEGIN {print $support / 100}") 
  timeout 1h "$path_gspan_executable" -s $(awk "BEGIN {print $support / 100}") -f "$path_formatted_dataset_gspan" -o
  exit_code=$?
  end_time=$(date +%s.%N)
  time_taken=$(echo "$end_time - $start_time" | bc)

  mv "${file_prefix}_gspan.txt.fp"  "$path_out/gspan$support"
  if [ $exit_code -eq 124 ] || [ ! -f "$path_out/gspan$support" ]; then
    touch "$path_out/gspan$support"
    $time_taken=3600
  fi

  echo "$support,gspan,$time_taken" >> "$csv_file"


  start_time=$(date +%s.%N)
  timeout 1h "$path_fsg_executable" -s$support "$path_formatted_dataset_fsg" "$path_out/fsg$support"
  exit_code=$?
  fsg_end_time=$(date +%s.%N)
  fsg_time=$(echo "$fsg_end_time - $start_time" | bc)
  mv "${file_prefix}_fsg.fp"  "$path_out/fsg$support"
  if [ $exit_code -eq 124 ] || [ ! -f "$path_out/fsg$support" ]; then
    touch "$path_out/fsg$support"
    $fsg_time=3600
  fi

  # Append FSG time to CSV file
  echo "$support,fsg,$fsg_time" >> "$csv_file"

  absolute_support2=$(python3 -c "from math import ceil; print(ceil(${support} * ${total_transactions} / 100.0))")
  start_time=$(date +%s.%N)
  timeout 1h "$path_gaston_executable" $absolute_support2 "$path_formatted_dataset_gaston" "$path_out/gaston$support"
  exit_code=$?
  gaston_end_time=$(date +%s.%N)
  gaston_time=$(echo "$gaston_end_time - $start_time" | bc)

  if [ $exit_code -eq 124 ] || [ ! -f "$path_out/gaston$support" ]; then
    touch "$path_out/gaston$support"
    $gaston_time=3600
  fi

  # Append Gaston time to CSV file
  echo "$support,gaston,$gaston_time" >> "$csv_file"

done
python3 plot.py $csv_file $save_plot 

echo "Execution completed. Results saved in $path_out."