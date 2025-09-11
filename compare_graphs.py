import sys


def read_edge_list(file_path):
    with open(file_path, 'r') as f:
        edges = [tuple(map(int, line.strip().split())) for line in f if line.strip()]
    return edges


def compare_graphs(edge_list1, edge_list2):
    set1 = set(edge_list1)
    set2 = set(edge_list2)

    missing_in_graph2 = set1 - set2
    missing_in_graph1 = set2 - set1

    return missing_in_graph1, missing_in_graph2


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python compare_graphs.py <edge_list1.txt> <edge_list2.txt>")
        sys.exit(1)

    edge_list1 = read_edge_list(sys.argv[1])
    edge_list2 = read_edge_list(sys.argv[2])

    missing_in_graph1, missing_in_graph2 = compare_graphs(edge_list1, edge_list2)

    print(f'Missing edges in graph 1: {missing_in_graph1}')
    print(f'Missing edges in graph 2: {missing_in_graph2}')
