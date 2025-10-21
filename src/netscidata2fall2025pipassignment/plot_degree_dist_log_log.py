import numpy as np
import matplotlib.pyplot as plt

def plot_degree_dist_log_log(degree_list):

    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['xtick.labelsize'] = 12
    plt.rcParams['ytick.labelsize'] = 12

    plt.figure(figsize=(10, 6))

    bins = np.logspace(np.log10(min(degree_list)), np.log10(max(degree_list)), 30)
    counts, bin_edges = np.histogram(degree_list, bins=bins)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    bin_widths = bin_edges[1:] - bin_edges[:-1]

    prob_density = counts / (len(degree_list) * bin_widths)

    mask = prob_density > 0
    bin_centers_filtered = bin_centers[mask]
    prob_density_filtered = prob_density[mask]

    plt.scatter(bin_centers, prob_density, color='#FF8C42', s=80, alpha=0.7, edgecolors='black', linewidth=0.5, zorder=3)
    plt.xlabel('k values')
    plt.ylabel('P(k)')
    plt.title('Degree Distribution (Power Law)', fontweight='bold')
    plt.xscale('log')
    plt.yscale('log')
    plt.grid(True, alpha=0.3, which='both', linestyle='--')

    ax = plt.gca()
    for spine in ax.spines.values():
        spine.set_linewidth(2.25)
    ax.tick_params(direction='in', which='both')

    plt.tight_layout()
    plt.savefig('problem_3_b_1.pdf', format='pdf', bbox_inches='tight', dpi=300)
    plt.show()