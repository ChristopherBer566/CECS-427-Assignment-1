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

    G = nx.read_gml(path)

    if G.is_directed():
        G = G.to_undirected()

    return nx.relabel_nodes(G, {n: str(n) for n in G.nodes()}, copy = True)

# for writing a .gml file 
def write_gml_file(G: nx.Graph, path: str) -> None:
    nx.write_gml(G, path)

def create_random_graph(n: int, c: float) -> nx.Graph:
    # defineing a equation to make a ER graph
    p = ( c * math.log(n)) / n
    
    if n <= 0:
        raise ValueError("n must be > 0")
    
    if n == 1:
        G = nx.Graph()
        G.add_node("0")
        return G

    p = max(0.0, min(1.0, p))
    G = nx.gnp_random_graph(n, p, seed = 42, directed = False)
    return nx.relabel_nodes(G, {i: str(i) for i in G.nodes()}, copy = True)

def multi_BFS(G: nx.Graph, leafs):
    leafs = [str(r) for r in leafs]
    missing = [r for r in leafs if r not in G]

    if missing:
        print(f"[BFS] Leafs not in graph: {missing} ", file=sys.stderr )
        return

    for l in leafs:
        distance = f"dist_{r}"
        parrent = f"parrent_{r}"

        for x in G.nodes():
            G.nodes[x][distance] = -1
            G.nodes[x][parrent] = ""

        dq = deque([r])
        G.nodes[r](distance) = 0

        while dq:
            x = dq.popleft()

            for y in G.neigbors(x):

                if G.nodes[y][distance] == -1:
                    G.nodes[y][distance] = G.nodes[u][distance] + 1
                    G.nodes[y][parrent] = x
                    dq.append(y)





# making command line reader / parser 
def command_reader():
    p = argparse.ArgumentParser(description= "Graph Operations")
    p.add_argument("--input", type = str, help = "A Path to input .gml")
    p.add_argument("--create_random_graph",type = float, nargs= 2, metavar = ("n" , "c"), help = "creates a ER graph using n nodes and p = ( c*ln(n) ) / n" ) 
    p.add_argument("--multi_BFS", nargs="+", metavar="root", help="One or more root node lables for Bfs")
    p.add_argument("--plot", action="store_true", help="Visualize Graph")
    p.add_argument("--output", type=str, help="Path to output .gml")

    return p


def main():

    parser = command_reader()
    args = parser.parse_args()
    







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
