import networkx as nx
import os
import sys


def load_graphs(graph_file, output_file):
    graphs = []

    with open(output_file, "w") as outw:
        with open(graph_file, "r") as gf:
            current_graph = nx.Graph() 
            written_edges = set()  # Track already written edges
            count = -1
            for line in gf:
                line = line.strip()
                if line == "#":  # Graph separator
                    if len(current_graph.nodes) > 0:
                        graphs.append(current_graph)
                    count+=1
                    outw.write(f"t # {count}\n")
                    current_graph = nx.Graph()  # Start a new graph
                    written_edges.clear()  # Reset written edges for new graph
                else:
                    parts = line.split()
                    if parts[0] == "v" and len(parts) >= 3:  # Node label
                        node_id, node_label = int(parts[1]), parts[2]
                        current_graph.add_node(node_id, label=node_label)
                        outw.write(f"v {node_id} {node_label}\n")  # Save node label 
                    elif parts[0] == "e" and len(parts) >= 4:  # Edge label
                        node1, node2, edge_label = int(parts[1]), int(parts[2]), parts[3]
                        edge_tuple = tuple(sorted((node1, node2)))  # Ensure undirected edge uniqueness

                        if edge_tuple not in written_edges:  # Check for duplicate edge
                            current_graph.add_edge(node1, node2, label=edge_label)
                            outw.write(f"e {node1} {node2} {edge_label}\n")  # Save edge label
                            written_edges.add(edge_tuple)  # Mark edge as written
                    else:
                        print(f"⚠️ Skipping malformed line: {line}")

        # Add the last graph if not empty
        if len(current_graph.nodes) > 0:
            graphs.append(current_graph)
    print(count+1)
    return graphs
args = sys.argv[1:]
graph_file = args[0]
output_file = args[1]
load_graphs(graph_file,output_file)

