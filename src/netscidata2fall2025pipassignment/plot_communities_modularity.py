import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import copy

def plot_communities_modularity(G):

    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    print(f"Is connected: {nx.is_connected(G)}")
    communities = nx.community.greedy_modularity_communities(G)
    communities = list(communities)

    partition_a = {}
    for community_id, community in enumerate(communities):
        for node in community:
            partition_a[node] = community_id

    modularity = nx.community.modularity(G, communities)
    N_communities = len(communities)


    print("Community sizes:")
    cmap = plt.colormaps['tab20']
    norm = plt.Normalize(vmin=0, vmax=N_communities-1)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    for i, community in enumerate(communities):
        color = sm.to_rgba(i)
        hex_color = '#{:02x}{:02x}{:02x}'.format(int(color[0]*255), int(color[1]*255), int(color[2]*255))
        print(f"  Community {i}: {len(community)} nodes - Color: {hex_color}")

    plt.figure(figsize=(14, 10))

    # Visualization Graph
    G_weighted = copy.deepcopy(G)
    for u, v in G_weighted.edges():
        if partition_a[u] == partition_a[v]:
            G_weighted[u][v]['weight'] = 10.0
        else:
            G_weighted[u][v]['weight'] = 0.1

    # Use spring layout with weights - same community nodes attract more strongly
    pos = nx.spring_layout(G_weighted, weight='weight', k=0.5, iterations=100, seed=55)


    node_colors = [partition_a[node] for node in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                        node_size=50, cmap='tab20', alpha=0.8)
    nx.draw_networkx_edges(G, pos, alpha=0.1, width=0.3)

    plt.title(f"Email Network - Community Detection\n{N_communities} communities, Modularity: {modularity:.4f}")
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('problem_2_a.pdf', format='pdf', bbox_inches='tight', dpi=300)
    plt.show()