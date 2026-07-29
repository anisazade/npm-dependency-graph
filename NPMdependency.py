import json
import sys
from Graph import Graph
import networkx as nx
from pyvis.network import Network
from collections import defaultdict

def read_package_lock(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def build_dependency_graph(lockfile, version, flags):
    dependency_graph = Graph()

    # create project node
    project_name = lockfile.get('name')
    project_version = lockfile.get('version')
    if project_version == None:
        project_version = ''
    project_vertex = dependency_graph.add_vertex(project_name, info = {'version': [project_version], project_version: {}})

    if not project_name:
        raise ValueError("No project name found in package-lock.json")

    if version in [2, 3]:
        if 'packages' in lockfile:
            process_dependencies_v2_v3(lockfile['packages'], dependency_graph, project_vertex, flags)
    else:
        raise ValueError("Unsupported lockfile version")

    return dependency_graph, project_name

def process_dependencies_v2_v3(packages, graph: Graph, project_vertex, flags):

    for pkg, details in packages.items():
        if pkg == "":
            if 'dependencies' in details:
                for dep in details['dependencies']:
                    graph.add_vertex(dep, info = {'version' : [] })
                    graph.add_edge(project_vertex.id, dep)

                    dep_version = details['dependencies'][dep]
                    project_version = project_vertex.info['version'][0]
                    project_vertex.info[project_version][dep] = dep_version
        
        elif pkg:
            dep_name = pkg.split('node_modules/')[-1]
            vertex = graph.add_vertex(dep_name, info = {'version' : [] })

            vertex_version = details.get('version')
            vertex.info['version'].append(vertex_version)
            vertex.info[vertex_version] = {}

            if 'dependencies' in details:
                set_dependencies('dependencies', vertex, details, graph)

            if 'devDependencies' in details and flags['dv']:
                set_dependencies('devDependencies', vertex, details, graph)

            if 'peerDependencies' in details and flags['pr']:
                set_dependencies('peerDependencies', vertex, details, graph)

            if 'optionalDependencies' in details and flags['op']:
                set_dependencies('optionalDependencies', vertex, details, graph)

            if 'bundledDependencies	' in details and flags['bn']:
                set_dependencies('bundledDependencies', vertex, details, graph)
            
            if 'resolutions' in details and flags['rs']:
                set_dependencies('resolutions', vertex, details, graph)

def set_dependencies(depType, pkg_vertex, pkg_details, graph: Graph):
    
    for sub_dep in pkg_details[depType]:
        graph.add_vertex(sub_dep, info = {'version' : [] })
        graph.add_edge(pkg_vertex.id, sub_dep)

        sub_dep_version = pkg_details[depType][sub_dep]
        pkg_vertex.info[pkg_details.get('version')][sub_dep] = sub_dep_version

def build_networkx(G, PKG):
    if G.has_node(PKG.id):
        return
    G.add_node(PKG.id, **PKG.info)
    for neighbor in PKG.neighbors:
        build_networkx(G, neighbor)
        G.add_edge(PKG.id, neighbor.id, **PKG.info)
    return G

def draw_interactive_graph(G, root_pkg_name):
    net = Network(notebook=True, width="2000px", height="2000px", directed=True)
    net.repulsion(node_distance=250, central_gravity=0.2, spring_length=100, spring_strength=0.05)

    for node, data in G.nodes(data=True):
        version = ''
        if vers := data.get('version'):
            if len(vers) == 1:
                version = vers[0]

        indegree = 0
        if data.get('indegree'):
            indegree = data.get('indegree')

        if node == root_pkg_name:
            net.add_node(node, label=f"{node}\n{version}", color='red', size = 5 + indegree * 3)
        else:
            net.add_node(node, label=f"{node}\n{version}", size = 7 + indegree * 1.5)

    for u, v, data in G.edges(data = True):

        lbl = ''
        if u_vers := data['version']:
            
            for ver in u_vers:
                if v in data[ver]:
                    lbl = data[ver][v]
                if len(u_vers) > 1:
                    lbl = f'version {ver} requirs {lbl}'

        net.add_edge(u, v, label = lbl)

    net.show("graph.html")

def main():
    lockfile = read_package_lock(sys.argv[1])
    version = lockfile.get('lockfileVersion')
    if not version:
        raise ValueError("No lockfileVersion found in package-lock.json")

    flags = defaultdict(lambda: False)
    PKG = None
    PKG_ver = None
    for arg in sys.argv[1:]:
        # devDependencies
        if arg == '-dv':
            flags['dv'] = True
        # peer dependencies
        elif arg == '-pr':
            flags['pr'] = True
        # optional dependencies 
        elif arg == '-op':
            flags['op'] = True
        # bundle dependencies
        elif arg == '-bn':
            flags['bn'] = True
        # resolutions
        elif arg == '-rs':
            flags['rs'] = True
        
        elif '-n' in sys.argv[1:]:
            PKG = sys.argv[sys.argv.index('-n')+1]
        elif '-v' in sys.argv[1:]:
            PKG_ver = sys.argv[sys.argv.index('-v')+1]
    
    dependency_graph, project_name = build_dependency_graph(lockfile, version, flags)
    dependency_graph.calculate_indegrees()

    if len(sys.argv) == 2:
        print("All dependencies of the project (direct and indirect):")
        for vertex in dependency_graph:
            print(vertex)

        print('size',dependency_graph.size)

    if PKG:
        if PKG in dependency_graph.vertices:
            PKG_vertex = dependency_graph.vertices[PKG]
            print(f'Package: {PKG}')
            print('Dependencies:')
            deps= get_dependencies(PKG_vertex, PKG_ver, set())
            for d in deps:
                print(d)
        else: 
            raise ValueError("No such package found in package-lock.json")
        
        draw_interactive_graph(build_networkx(nx.DiGraph(), PKG_vertex), PKG)
    else: 
        draw_interactive_graph(build_networkx(nx.DiGraph(), dependency_graph.vertices[project_name]), project_name)
      
def get_dependencies(pkg, pkg_ver, deps):
    versions = pkg.info['version']
    if pkg_ver:
        for dep, ver in pkg.info[pkg_ver].items():
            deps.add(f'{dep} {ver}')

        for n in pkg.neighbors:
            get_dependencies(n, None ,deps)
    
    else:
        for v in versions:
            for dep, ver in pkg.info[v].items():
                deps.add(f'{dep} {ver}')

            for n in pkg.neighbors:
                get_dependencies(n, None, deps)

    return deps

main()