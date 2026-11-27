# Semantic and Social Web – Network Analysis of Twitter and Stack Overflow

University assignment for the **Semantic and Social Web** course, written in Python. It
works with data from a Twitter profile, builds a small social graph from it, and then
analyses a larger **Stack Overflow** interaction network: building the graph, splitting it
into subgraphs and computing graph metrics.

> Some parts of the code were provided by the course instructor and some were written with the help of ChatGPT.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-graphs-orange)
![Status](https://img.shields.io/badge/status-coursework-lightgrey)

## Table of Contents

- [Overview](#overview)
- [Technologies](#technologies)
- [Repository Structure](#repository-structure)
- [The Three Parts](#the-three-parts)
- [Getting Started](#getting-started)
- [Known Issues](#known-issues)
- [Author](#author)

## Overview

The goal of the assignment was to:

1. retrieve and display the data of a Twitter profile through the Twitter API,
2. build a network from the data of our own profile and of another profile and measure it,
3. build a network from a Stack Overflow data file, split it into subgraphs and compute metrics.

## Technologies

- **Python 3**
- **[python-twitter](https://github.com/bear/python-twitter)** for the Twitter API
- **[NetworkX](https://networkx.org/)** for graphs and graph metrics
- **NumPy** and **pandas** for data handling
- **Matplotlib** for plots and graph drawings

## Repository Structure

```
.
├── query1_assigment.py        # Part 1 – Twitter API: show the profile
├── query_2_assigment.py       # Part 2 – small Twitter network and its metrics
├── query3_stackoverflow.py    # Part 3 – Stack Overflow network, subgraphs, components
└── README.md
```

The scripts read data files that are not included in the repository:

| File | Used by | Description |
|------|---------|-------------|
| `Ego.csv`, `users_friends.csv` | Part 2 | Data exported from the Twitter profiles |
| `sx-stackoverflow-a2q.txt` | Part 3 | Stack Overflow temporal network, one interaction per line: two user ids and a timestamp. It comes from the [SNAP Stack Exchange datasets](https://snap.stanford.edu/data/sx-stackoverflow.html) |

## The Three Parts

### Part 1 – Twitter profile (`query1_assigment.py`)

Connects to the Twitter API with `python-twitter` and prints the profile information of the
authenticated account using `VerifyCredentials()`.

### Part 2 – Twitter network (`query_2_assigment.py`)

Builds an undirected graph with NetworkX from a list of connections between the profiles,
then prints:

- number of nodes and edges,
- average shortest path length,
- average clustering coefficient,
- average degree,

and draws the **degree histogram** and the **graph** (spring layout).

### Part 3 – Stack Overflow network (`query3_stackoverflow.py`)

1. Reads the interactions file and builds a **directed graph** (`DiGraph`), using the timestamp as an edge weight.
2. Splits the graph into **subgraphs** of 5 nodes each.
3. Replays the subgraphs one by one, waiting for the time difference between interactions, and for each one shows the graph drawing and its degree distribution, together with the average degree of the whole graph.
4. Finds the **connected components** and draws each one with its degree distribution.
5. Counts the nodes that appear in more than one component.

## Getting Started

### Prerequisites

- Python 3.8 or newer

```bash
pip install python-twitter networkx numpy pandas matplotlib
```

### Twitter credentials (Part 1)

The four credential variables in `query1_assigment.py` are empty. Part 1 needs your own API
keys. **Never write them in the source file or commit them to GitHub.** Keep them in
environment variables:

```bash
export TWITTER_CONSUMER_KEY="..."
export TWITTER_CONSUMER_SECRET="..."
export TWITTER_ACCESS_TOKEN_KEY="..."
export TWITTER_ACCESS_TOKEN_SECRET="..."
```

and read them in the script:

```python
import os
import twitter

api = twitter.Api(
    consumer_key=os.environ["TWITTER_CONSUMER_KEY"],
    consumer_secret=os.environ["TWITTER_CONSUMER_SECRET"],
    access_token_key=os.environ["TWITTER_ACCESS_TOKEN_KEY"],
    access_token_secret=os.environ["TWITTER_ACCESS_TOKEN_SECRET"],
)
```

> Twitter's (X) API access rules and pricing have changed since this library was written, so
> the call may not work with a free developer account.

### Run

```bash
python query1_assigment.py
python query_2_assigment.py
python query3_stackoverflow.py
```

Place the data files in the same folder as the scripts first.

## Known Issues

A code review found problems that affect the results:

**Part 1**

- The credentials are empty, so the script fails until you provide your own keys. Part 1 also depends on Twitter (X) API access, which may no longer be available for free.

**Part 2**

- The average degree is computed as `2 × nodes / edges`; the correct formula is `2 × edges / nodes`.
- The degree histogram receives `(node, degree)` pairs instead of only the degrees, which will probably raise an error. The list `degrees_num` is meant for this.
- The two CSV files are read but never used. The graph is built from a hard-coded list of two connections, so the metrics are trivial.

**Part 3**

- The file-reading loop has a nested `for` over the same file. It reads the whole file and keeps only about one edge per 50,000 lines, instead of the first 50,000 edges.
- `components` is used at the end of the script but only exists inside the function `connected_components`, which causes a `NameError`.
- `connected_components` computes the weakly connected components and then overwrites them with the strongly connected ones.
- Strongly connected components never share nodes, so the "common nodes" count is always 0.
- The timestamps are treated as milliseconds, while the SNAP data uses seconds.
- Drawing every component can open thousands of plots on a large graph.

## Author

**Giannis Stamoulakatos** – [@giannistamoulakatos](https://github.com/giannistamoulakatos)
