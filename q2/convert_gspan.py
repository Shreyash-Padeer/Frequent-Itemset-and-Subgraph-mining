import sys

def convert_to_graph_transaction(input_file, output_file):

    mappings = ["Br", "C", "Cl", "F", "H", "I", "N", "O", "P", "S", "Si"]

    itr = 0

    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        while True:

            line = infile.readline().strip()
            while line == "":
                line = infile.readline().strip()

                if not line:
                    break
            

            if not line:
                break
            
            if line.startswith('#'):
                graph_id = line[1:] 
                outfile.write(f"t # {itr}\n")
                itr += 1
            else:
                # If the line doesn't start with '#', it's unexpected
                raise ValueError(f"Unexpected line format: {line}")
            
            # nodes
            num_nodes = int(infile.readline().strip())
            

            for node_id in range(num_nodes):
                label = infile.readline().strip()
                labeli = mappings.index(label)
                outfile.write(f"v {node_id} {labeli}\n")
            
            # edges
            num_edges = int(infile.readline().strip())

            for _ in range(num_edges):
                edge_info = infile.readline().strip().split()
                if len(edge_info) == 3:  # Ensure the line has source, destination, and edge type
                    source_id = int(edge_info[0])
                    dest_id = int(edge_info[1])
                    edge_type = edge_info[2]
                    outfile.write(f"e {source_id} {dest_id} {edge_type}\n")
                else:
                    raise ValueError(f"Unexpected edge format: {' '.join(edge_info)}")

if len(sys.argv) < 2:
    print("Usage: python3 convert_gspan.py <path_dataset> <path_formatted_dataset>")
    sys.exit(1)

path_dataset = sys.argv[1]
path_formatted_dataset = sys.argv[2]

convert_to_graph_transaction(path_dataset, path_formatted_dataset)
# convert_to_graph_transaction('167.txt_graph', '167_gspan.txt')