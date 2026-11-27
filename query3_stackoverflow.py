import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import time
from collections import Counter

def create_subgraphs(G, batch_size):
    nodes = list(G.nodes())
    subgraphs = []
    for i in range(0, len(nodes), batch_size):
        batch_nodes = nodes[i:i + batch_size]
        subG = G.subgraph(batch_nodes)
        subgraphs.append(subG)
    return subgraphs


def plot_degree_distribution(G, title):
    degrees = [deg for _, deg in G.degree()]
    plt.figure()
    plt.hist(degrees, bins='auto')
    plt.title(title)
    plt.xlabel('Degree')
    plt.ylabel('Frequency')
    plt.show()

#Εμφάνιση Γράφου
def visualize_subgraphs(subgraphs):
    num_subgraphs = len(subgraphs)
    cols = 3
    rows = (num_subgraphs + cols - 1) // cols
    plt.figure(figsize=(15, 5 * rows))

    for i, subG in enumerate(subgraphs):
        plt.subplot(rows, cols, i + 1)
        pos = nx.spring_layout(subG)
        nodes = nx.draw_networkx_nodes(subG, pos, alpha=0.8)
        nodes.set_edgecolor('k')
        nx.draw_networkx_labels(subG, pos, font_size=8)
        nx.draw_networkx_edges(subG, pos, width=1.0, alpha=0.2)
        plt.title(f"Subgraph {i + 1}")

    plt.show()

def connected_components(G):
    components = list(nx.weakly_connected_components(G))  
    components = list(nx.strongly_connected_components(G))  
    for i, component in enumerate(components):
        subG = G.subgraph(component).copy()
        print(f"Component {i + 1}: {len(component)} nodes")
        visualize_subgraphs([subG])
        plot_degree_distribution(subG, f'Degree Distribution of Component {i + 1}')


def compute_common_nodes(components):
    all_nodes = []
    for component in components:
        all_nodes.extend(component)
    node_counts = Counter(all_nodes)
    common_nodes = [node for node, count in node_counts.items() if count > 1]
    return len(common_nodes)

#Δημιουργία του γράφου

Graph_stack=nx.DiGraph()
timelist=[]
chowd_share=0

with open('sx-stackoverflow-a2q.txt', 'r') as file:
    for line in file:
        for i, line in enumerate(file):
            if i >= 50000:
                break
        data = line.split()
        node1 = data[0]
        node2 = data[1]
        weight = int(data[2])
        Graph_stack.add_edge(node1, node2, weight=int(weight))
        timelist.append(weight)


start_time = timelist[0]
relative_times = [(t - start_time) for t in timelist]
batch_size = 5
subgraphs = create_subgraphs(Graph_stack, batch_size)

#Υπολογισμός μετρικών του γράφου
for i, subG in enumerate(subgraphs):
    if i < len(relative_times):
        wait_time = relative_times[i] if i == 0 else relative_times[i] - relative_times[i - 1]
        wait_time = min(wait_time, 1000)
        print(f"Waiting for {wait_time / 1000.0} seconds")
        time.sleep(wait_time / 1000.0)
        degrees_stack=Graph_stack.degree()
        degrees_number=[item[1]for item in degrees_stack]
        deg=np.mean(degrees_number)
        print('Βαθμοί= ' ,deg)
        visualize_subgraphs([subG])
        print(f"Subgraph {i + 1} visualized at time: {relative_times[i]} ms")
        plot_degree_distribution(subG, f'Degree Distribution of Subgraph {i + 1}')
connected_components(Graph_stack)       

for i, component in enumerate(components):
    subG = Graph_stack.subgraph(component).copy()
    print(f"Component {i + 1}: {len(component)} nodes")
    visualize_subgraphs([subG])
    plot_degree_distribution(subG, f'Degree Distribution of Component {i + 1}')

# Υπολογισμός του πλήθους των κοινών κόμβων
common_nodes_count = compute_common_nodes(components)
print(f"Common nodes count across all components: {common_nodes_count}")

