import networkx as nx
import sys

def filter_graphs(input_file):
    output_file = input_file  # Overwrite the same file
    graphs = []
    current_graph = nx.Graph()
    graph_data = []  # Stores graph lines for writing back

    with open(input_file, "r") as f:
        lines = f.readlines()

    temp_graph_data = []
    for line in lines:
        line = line.strip()
        if not line:  # Skip empty lines
            continue

        if line.startswith("t"):  # Graph separator
            if len(current_graph.edges) <= 5 and temp_graph_data:  # Save graph if edges ≤ 5
                graph_data.extend(temp_graph_data)
                graphs.append(current_graph)

            # Start a new graph
            current_graph = nx.Graph()
            temp_graph_data = [line]  # Store graph lines
        else:
            parts = line.split()
            if parts[0] == "v":
                current_graph.add_node(int(parts[1]), label=parts[2])
            elif parts[0] == "e":
                current_graph.add_edge(int(parts[1]), int(parts[2]), label=parts[3])
            
            temp_graph_data.append(line)

    if len(current_graph.edges) <= 5 and temp_graph_data:
        graph_data.extend(temp_graph_data)

    with open(output_file, "w") as f:
        f.write("\n".join(graph_data) + "\n")

# Example Usage
args = sys.argv[1:]
train_file = args[0]
filter_graphs(train_file)
