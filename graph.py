
import argparse
import networkx as nx
import matplotlib.pyplot as plt
# Using this to have access to the math.log(n) function
import math
# using this for command line arguments
import sys
from collections import deque


# for reading a .gml file
def read_gml_file(path: str) -> nx.Graph:
    Graph = nx.read_gml(path)
    if Graph.is_directed():
        Graph = Graph.to_undirected()
    return nx.relable_nodes(Graph, {n: str(n) for n in Graph.nodes()}, copy = True)

# for writing a .gml file 
def write_gml_file(G: nx.Graph, Path: str) -> None:
    nx.write_gml(G, path)



def main():
    parser = argparse.ArgumentParser(
        #description=""
    )

    # Input .gml file.
    parser.add_argument(
        "--input",
        type=argparse.FileType("r"),  # "r" = read mode
        help="A path to the input file"
    )

    # Creates a random graph using n and c.
    # G(n, p) where p = c/n
    parser.add_argument(
        "--create_random_graph",
        type=int, 
        nargs=2,
    )

    # Multiple Breadth First Searches
    parser.add_argument(
        "--multi_BFS",
        type=int,
        nargs="+",       
        help="A list of nodes to BFS with"
    )

    parser.add_argument(
        "--analyze"
    )

    # Maybe this one could be a boolean
    parser.add_argument(
        "--plot",
        
    )

    # Output .gml file.
    parser.add_argument(
        "--output",
        type=argparse.FileType("w"),  # "w" = read mode
        help="A path to the input file"
    )

    args = parser.parse_args()


    # From here down is just me testing to see if the IO is working correctly.
    # print(args.multi_BFS)

    """
    # Opening an input file
    with args.input as f:
        contents = f.read()
        print(contents)

    # Writing to output file
    with args.output as out:
        contents = "This too - is just a test ... for output though." 
        out.write(contents)
    """

    if args.create_random_graph:
        nValue, cValue = args.create_random_graph
        pValue = cValue/nValue
        randomGraph = nx.gnp_random_graph(nValue, pValue)

        # I pulled this part straight from Google AI, but we can add/remove any of these arguments
        nx.draw(randomGraph, with_labels=True, node_color='skyblue', node_size=700, font_size=10, font_weight='bold')
        plt.title("Testing a random graph.")

        # Display the plot
        plt.show()


main()
