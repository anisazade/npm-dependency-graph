# npm-dependency-graph

A Python application that parses an npm `package-lock.json` file and generates an interactive dependency graph.

## Features

- Build a dependency graph from an npm `package-lock.json` file.
- Visualize each package as a graph node connected by directed dependency edges.
- Scale node size based on the number of packages that depend on it, making important packages easy to identify.
- Highlight the root project node in red.
- Export the graph as an interactive HTML file named `graph.html`.
- Generate the complete dependency graph for a project or focus on a single package.
- Optionally include different dependency types.

## Installation

Create and activate a virtual environment, then install the required dependencies.

```bash
pip install -r requirements.txt
```

## Usage

Generate the complete dependency graph:

```bash
python3 NPMdependency.py <lock-file-path> [options]
```

> Only `package-lock.json` files with lockfileVersion 2 or 3 are currently supported.

### Available Options

| Option | Description                      |
| ------ | -------------------------------- |
| `-dv`  | Include development dependencies |
| `-pr`  | Include peer dependencies        |
| `-op`  | Include optional dependencies    |
| `-bn`  | Include bundled dependencies     |
| `-rs`  | Include resolutions              |

By default, only regular dependencies are included.

### Generate the Graph for a Specific Package

To visualize only the dependency graph of a specific package contained in the lock file:

```bash
python3 NPMdependency.py <lock-file-path> -n <package-name> [-v <package-version>] [options]
```

- `-n <package-name>` — Name of the target package (required)
- `-v <package-version>` — Package version (optional)

> The specified package must exist somewhere within the provided `package-lock.json` file.
