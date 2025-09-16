import argparse
import networkx as nx
import matplotlib.pyplot as plt
# Using this to have access to the math.log(n) function
import math
# using this for command line arguments and error reporting
import sys
# Using thins module for the append and pop functions within module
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


#Function that will gnerated a new ER Graph with "n" amount of nodes
def create_random_graph(n: int, c: float) -> nx.Graph:
   
    
    if n <= 0:
        raise ValueError("n must be > 0")
    
    if n == 1:
        G = nx.Graph()
        G.add_node("0")
        return G

    # defineing a equation to make a ER graph
    p = ( c * math.log(n)) / n

    p = max(0.0, min(1.0, p))

    G = nx.gnp_random_graph(n, p, directed = False)

    return nx.relabel_nodes(G, {i: str(i) for i in G.nodes()}, copy = True)


# Function that will compute the BFS tree from designated nodes
def multi_BFS(G: nx.Graph, leafs):
    leafs = [str(r) for r in leafs]
    
    #checks if the users puts in a vaild leaf / node for BFS
    missing = [r for r in leafs if r not in G]
    # If the user enters a invalid leaf / node will print Error message
    if missing:
        print(f"[BFS] Leafs not in graph: {missing} ", file=sys.stderr )
        return

    for l in leafs:
        distance = f"dist_{l}"
        parent = f"parent_{l}"

        for x in G.nodes():
            G.nodes[x][distance] = -1
            G.nodes[x][parent] = ""

        dq = deque([l])
        G.nodes[l][distance] = 0


        while dq:
            x = dq.popleft()

            for y in G.neighbors(x):

                if G.nodes[y][distance] == -1:
                    G.nodes[y][distance] = G.nodes[x][distance] + 1
                    G.nodes[y][parent] = x
                    dq.append(y)


# Function that will perform struct. Analyses on graph
def analyze(G: nx.Graph):
    #Finding connected nodes
    parts = list (nx.connected_components(G))

    for part_id, parts in enumerate(parts):
        for x in parts:
            G.nodes[x]["part_id"] = part_id
    
    # defineing varibable for a Isolated node
    isolated = [ y for y, z in G.degree() if z ==0] 
    # checking if there is any isolated nodes
    for y in G.nodes():
        G.nodes[y]["is_isolated"] = (y in isolated)

    # detects if there is any cycles
    contain_cycle = len(nx.cycle_basis(G)) > 0
    # caculating the density of the graph
    density =  nx.density(G)

    # getting the Average shortest path for the whole graph
    ave_short_path_len_all = None
    ave_short_path_len_long = None
    
    if G.number_of_nodes() >= 2:
        if nx.is_connected(G):
            ave_short_path_len_all = nx.average_shortest_path_length(G)

        else:
            long_nodes = max(parts, key=len)
            H = G.subgraph(long_nodes).copy()
            if H.number_of_nodes() >= 2:
                ave_short_path_len_all = nx.average_shortest_path_length(H)


    #print statements for the analysis summery
    print("Summary of Analysis of Graph: ")
    print(f"  - Number of nodes:  {G.number_of_nodes()} " )
    print(f"  - Number of edges:  {G.number_of_edges() } ")
    print(f"  - Number of components:  {len(parts) } ")
    print(f"  - contains a cycle:  {contain_cycle} " )
    print(f"  - Number of Isolated nodes:  {len(isolated)}   (isolated nodes:   {isolated})")
    print(f"  - density:  {density} " )
    print(f"  - average shortest path length that is connected:  {ave_short_path_len_all} " )
    print(f"  - average shortest path length that is the largest component:  {ave_short_path_len_long} " )

   
# Function that visualizes the graph
def plot_graph(G: nx.Graph, title="Graph"):
    position = nx.spring_layout(G)

    plt.figure(figsize=(8, 6))

    nx.draw(G, position, with_labels=True, node_color="blue", node_size= 250, font_size=10, font_weight="bold")
    plt.title(title)
    plt.axis("off")
    plt.show()

     

# making command line reader / parser 
def command_reader():
    p = argparse.ArgumentParser(description= "Graph Operations")
    p.add_argument("--input", type = str, help = "A Path to input .gml")
    p.add_argument("--create_random_graph",type = float, nargs= 2, metavar = ("n" , "c"), help = "creates a ER graph using n nodes and p = ( c*ln(n) ) / n" )
    p.add_argument("--analyze", action="store_true", help="Run struct. analyses")
    p.add_argument("--multi_BFS", nargs="+", metavar="root", help="One or more root node lables for Bfs")
    p.add_argument("--plot", action="store_true", help="Visualize Graph")
    p.add_argument("--output", type=str, help="Path to output .gml")

    return p



def main():

    parser = command_reader()
    args = parser.parse_args()

    if args.create_random_graph:
        n_raw, c_raw = args.create_random_graph
        n = int(n_raw)
        c = float(c_raw)
        G = create_random_graph(n, c)
        
        print(f"[gen] n={n}, p={(c*math.log(max (n, 2)))/max(n,1):.6f}, "f"|V|={G.number_of_nodes()}, |E|={G.number_of_edges()}")

    elif args.input:
        G = read_gml_file(args.input)
        print(f"[io] Loaded {args.input}: |V|={G.number_of_nodes()}, |E|={G.number_of_edges()}")

    else:
        print("Error: please provide a input file or create random graph", file=sys.stderr)
        return

    if args.multi_BFS:
        multi_BFS(G, args.multi_BFS)
        print(f"[bfs] Computed trees for roots:  {', '.join(map(str, args.multi_BFS))}")
    
    if args.analyze:
        analyze(G)

    if args.plot:
        plot_graph(G, title="Graph")

    if args.output:
        write_gml_file(G, args.output)
        print(f"[io] Wrote graph to {args.output}")


if __name__ == "__main__":
    main()
