import numpy as np
import sys

def filter_graphs(input_graph_file, index_file, output_graph_file):
    # Load excluded indices from numpy file
    excluded_indices = set(np.load(index_file))

    with open(input_graph_file, "r") as infile:
        graph_lines = infile.readlines()

    filtered_graphs = []
    current_graph = []
    graph_index = 0

    # Parse graphs and filter based on index
    for line in graph_lines:
        line = line.strip()
        if line.startswith("t"):  # Graph identifier line
            if current_graph and graph_index not in excluded_indices:
                filtered_graphs.append("\n".join(current_graph) + "\n")
            current_graph = [line]
            # graph_index = int(line.split()[1])  # Extract graph index
            graph_index+=1
        else:
            current_graph.append(line)

    if current_graph and graph_index not in excluded_indices:
        filtered_graphs.append("\n".join(current_graph) + "\n")

    with open(output_graph_file, "w") as outfile:
        outfile.writelines(filtered_graphs)

args = sys.argv[1:]
subgraphs = args[0]
final_file = args[1]
filter_graphs(subgraphs, "irrelevant_features.npy", final_file)
