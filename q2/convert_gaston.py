import sys


node_integer_mapping = {'Br': 0, 'C': 1, 'Cl': 2, 'F': 3, 'H': 4, 'I': 5, 'N': 6, 'O': 7, 'P': 8, 'S': 9, 'Si': 10}

transaction_count = 1
class Graph:

    def __init__(self, graph_id):
        self.graph_id = graph_id
        self.n_nodes = None
        self.n_edges = None
        self.node_labels = []
        self.node_integer_labels = {}
        self.edges = []


def gaston_format(inpu_data_path, output_data_path):

    all_graphs = []

    with open(inpu_data_path, 'r') as f:
        graph_structure = f.readlines()

    
    i = 0

    while(i < len(graph_structure)):
        
        assert graph_structure[i].startswith('#')
        
        temp_graph = Graph(graph_structure[i][1:-1])
        i += 1
        
        temp_graph.n_nodes = int(graph_structure[i][:-1])
        i += 1
        
        j = 0
        while(j < temp_graph.n_nodes):
            temp_graph.node_labels.append(graph_structure[i][:-1])
            i += 1
            j += 1

        temp_graph.n_edges = int(graph_structure[i][:-1])
        i += 1
        
        j = 0
        while(j < temp_graph.n_edges):
            temp_list = graph_structure[i].split()
            temp_graph.edges.append((int(temp_list[0]), int(temp_list[1]), int(temp_list[2])))
            j += 1
            i += 1

        i += 1

        all_graphs.append(temp_graph)
    

    # transaction_count = 1

    def write_graph(file, graph):
        global transaction_count

        file.write(f't # {transaction_count}\n')

        for i in range(0, graph.n_nodes):
            file.write(f'v {i} {node_integer_mapping[graph.node_labels[i]]}\n')

        for i in range(0, graph.n_edges):
            file.write(f'e {graph.edges[i][0]} {graph.edges[i][1]} {graph.edges[i][2]} \n')

        transaction_count += 1

    file = open(output_data_path, 'w')

    for graph in all_graphs:
        write_graph(file, graph)

    file.close()

    print(transaction_count-1)


if __name__ == '__main__':

    if len(sys.argv) < 2:
        print("Usage: python3 convert_gaston.py <path_dataset> <path_formatted_dataset>")
        sys.exit(1)

    path_dataset = sys.argv[1]
    path_formatted_dataset = sys.argv[2]

    gaston_format(path_dataset, path_formatted_dataset)