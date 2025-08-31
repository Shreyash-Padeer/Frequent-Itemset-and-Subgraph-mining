import numpy as np
# import argparse
import sys

def parse_graph_file(filename,num_graphs):
    features = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line.startswith('x '):
                indices = list(map(int, line.split()[1:]))
                features.append(indices)
    
    num_features = len(features)
    binary_matrix = np.zeros((num_graphs, num_features), dtype=int)
    
    for feature_idx, graph_indices in enumerate(features):
        binary_matrix[graph_indices, feature_idx] = 1  # Set 1 where feature is present
    
    return binary_matrix

args = sys.argv[1:]
filename = args[0]
num_graphs = int(args[1])
binary_matrix = parse_graph_file(filename,num_graphs)
np.save("binary_matrix.npy", binary_matrix)