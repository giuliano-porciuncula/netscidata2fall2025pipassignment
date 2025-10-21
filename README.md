# Network Science Data 2 - Assignment 2 Problem 4 Tools

A Python package providing tools for generating power-law distributed networks, community detection, and visualization.

## Features

- **Power-law degree distribution generation** using inverse transform sampling
- **Community size generation** with constraints
- **Network visualization** with community detection algorithms
- **Log-log scale plotting** for degree distributions
- Support for modularity-based and blockmodel community detection

## Installation

### From PyPI (once published)
```bash
pip install netscidata2fall2025pipassignment
```

### From GitHub
```bash
pip install git+https://github.com/giuliano-porciuncula/netscidata2fall2025pipassignment.git
```

### For Development
```bash
git clone https://github.com/giuliano-porciuncula/netscidata2fall2025pipassignment.git
cd netscidata2fall2025pipassignment
pip install -e ".[dev]"
```

## Quick Start

```python
from netscidata2fall2025pipassignment import (
    generate_powerlaw_degree_list,
    generate_community_sizes,
    plot_degree_dist_log_log,
    plot_communities_modularity
)

# Generate power-law distributed degrees
gamma = 3.0
kmed = 10
n_nodes = 1000000

degree_list = generate_powerlaw_degree_list(gamma, kmed, n_nodes)

# Plot the degree distribution
plot_degree_dist_log_log(degree_list)

# Generate community sizes
beta = 2.0
community_sizes = generate_community_sizes(degree_list, beta)

# Create a graph and visualize communities
import networkx as nx
G = nx.karate_club_graph()  # Example graph
plot_communities_modularity(G)
```

## Available Functions

### `ktransform(u, gamma, kmed)`
Transform a uniform random variable to a power-law distributed degree.

**Parameters:**
- `u` (float): Uniform random variable [0, 1]
- `gamma` (float): Power-law exponent
- `kmed` (float): Median degree

**Returns:**
- `float`: Power-law distributed degree value

### `Stransform(u, beta, Smin)`
Transform a uniform random variable to a power-law distributed community size.

**Parameters:**
- `u` (float): Uniform random variable [0, 1]
- `beta` (float): Power-law exponent for community sizes
- `Smin` (float): Minimum community size

**Returns:**
- `float`: Power-law distributed community size

### `generate_powerlaw_degree_list(gamma, kmed, n_nodes)`
Generate a list of power-law distributed degrees.

**Parameters:**
- `gamma` (float): Power-law exponent
- `kmed` (float): Median degree
- `n_nodes` (int): Number of nodes

**Returns:**
- `list`: List of degree values

### `generate_community_sizes(degree_list, beta)`
Generate community sizes constrained by the degree distribution.

**Parameters:**
- `degree_list` (list): List of node degrees
- `beta` (float): Power-law exponent for community sizes

**Returns:**
- `list`: List of community sizes

### `plot_degree_dist_log_log(degree_list)`
Plot degree distribution in log-log scale with publication-quality formatting.

**Parameters:**
- `degree_list` (list): List of degree values

### `plot_communities_modularity(G)`
Visualize network with community detection using modularity maximization.

**Parameters:**
- `G` (networkx.Graph): NetworkX graph object

## Dependencies

- numpy >= 1.20.0
- networkx >= 2.5
- matplotlib >= 3.3.0
- graph-tool >= 2.40 (not available on Windows)

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

**Giuliano Porciuncula**
- Email: porciunculaguedes.g@northeastern.edu
- GitHub: [@giuliano-porciuncula](https://github.com/giuliano-porciuncula)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Citation

If you use this package in your research, please cite:

```bibtex
@software{porciuncula2025netsci,
  author = {Porciuncula, Giuliano},
  title = {Network Science Data 2 - Assignment 2 Problem 4 Tools},
  year = {2025},
  url = {https://github.com/giuliano-porciuncula/netscidata2fall2025pipassignment}
}
```

## Acknowledgments

Developed as part of Network Science Data 2 course assignment, Fall 2025, Northeastern University.
