# npm-dependency-graph

A Python application that parses an npm `package-lock.json` file and generates an interactive dependency graph.

Each package is represented as a node, and dependency relationships are represented as directed edges. Packages that have a higher number of dependents are displayed with larger nodes, making it easier to identify the most influential packages within a project. The root project node is highlighted in **red**.

The generated graph is exported as an **HTML** file, which can be opened and explored in any modern web browser.

## Features

* Build a dependency graph from an npm `package-lock.json` file.
* Visualize packages as graph nodes connected by directed dependency edges.
* Scale node size based on the number of packages depending on it.
* Highlight the root project node in red.
* Export the graph as an interactive HTML file named `graph.html`.
* Generate the complete dependency graph or focus on a single package.
* Optionally include different dependency types.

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

#### Arguments

* `-n <package-name>` — Name of the target package (required)
* `-v <package-version>` — Package version (optional)

The specified package must exist somewhere within the provided `package-lock.json` file.

## Output

The program generates an interactive HTML file containing the dependency graph. Open the generated file in any modern web browser to explore package relationships by zooming, panning, and interacting with the graph.

## About

This project was developed as part of a university Algorithms course. It applies graph data structures and graph analysis techniques to model and visualize dependency relationships within JavaScript projects by constructing an interactive dependency graph from an npm `package-lock.json` file.
