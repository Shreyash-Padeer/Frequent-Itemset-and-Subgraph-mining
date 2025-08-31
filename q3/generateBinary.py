import networkx as nx
import numpy as np
from networkx.algorithms import isomorphism
import os
from multiprocessing import Pool, cpu_count
import sys

def load_graphs(graph_file):
    graphs = []

    with open(graph_file, "r") as gf:
        current_graph = nx.Graph()  # Use nx.DiGraph() if directed
        for line in gf:
            line = line.strip()
            if not line:
                continue
            if line.startswith("t") or line.startswith("#") :  # Graph separator
                if len(current_graph.nodes) > 0:
                    graphs.append(current_graph)
                current_graph = nx.Graph()  # Start a new graph
            elif line.startswith("x"):
                continue
            else:
                parts = line.split()
                if parts[0] == "v" and len(parts) >= 3:  # Node label
                    node_id, node_label = int(parts[1]), parts[2]
                    current_graph.add_node(node_id, label=node_label)
                elif parts[0] == "e" and len(parts) >= 4:  # Edge label
                    node1, node2, edge_label = int(parts[1]), int(parts[2]), parts[3]
                    current_graph.add_edge(node1, node2, label=edge_label)

        # Add the last graph if not empty
        if len(current_graph.nodes) > 0:
            graphs.append(current_graph)

    return graphs

def is_subgraph(supGraph, subGraph):
    node_match = lambda n1, n2: n1["label"] == n2["label"]
    edge_match = lambda e1, e2: e1["label"] == e2["label"]
    
    GraphMatcher = isomorphism.GraphMatcher(supGraph, subGraph, node_match=node_match, edge_match=edge_match)
    return GraphMatcher.subgraph_is_isomorphic()

def check_subgraphs_for_graph(args):
    G, subgraphs = args
    return [1 if is_subgraph(G, H) else 0 for H in subgraphs]

args = sys.argv[1:]
graph_file = args[0]
frequentSubgraphPath = args[1]
save_file = args[2]

training_graphs = load_graphs(graph_file)
subgraphs = load_graphs(frequentSubgraphPath)

# Generate presence matrix
num_train = len(training_graphs)
num_subgraphs = len(subgraphs)
print(num_train)
print(num_subgraphs)

num_workers = min(cpu_count(), 8)  # Adjust based on CPU cores
with Pool(processes=num_workers) as pool:
    results = list(pool.imap(check_subgraphs_for_graph, [(G, subgraphs) for G in training_graphs]), total=num_train)

# Convert results to a numpy array
one_hot_matrix = np.array(results)
np.save(save_file, one_hot_matrix)

