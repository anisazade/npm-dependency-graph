class Vertex:
    def __init__(self, vertex_id, info = {}):
        self.id = vertex_id
        self.info = info
        self.neighbors = []

    def add_neighbor(self, neighbor):
        if neighbor not in self.neighbors:
            self.neighbors.append(neighbor)

    def has_neighbores(self):
        return len(self.neighbors > 0)

    def __str__(self):
        s = []
        for v in self.info['version']:
            v_ = f' version {v} '
            if self.info.get(v):
                v_ += 'Requires: '
            for dep, version in self.info.get(v).items():
                v_ += f'{dep} '
                v_ += f'{version} ,'
            s.append(v_[:-1])
        s = ''.join(str for str in s)

        return f'Package {self.id} {s}'

class Graph:

    def __init__(self):
        self.vertices = {}
        self.size = 0

    def __iter__ (self):
        return iter(self.vertices.values())
    
    def __contains__(self, vertex_id):
        return vertex_id in self.vertices

    def add_vertex(self, vertex, info = {}):
        if vertex not in self.vertices:
            self.vertices[vertex] = Vertex(vertex, info = info)
            self.size += 1

        return self.vertices[vertex]

    def add_edge(self, v1, v2):
        if v1 in self.vertices and v2 in self.vertices:
            self.vertices[v1].add_neighbor(self.vertices[v2])
            return True
        else: 
            return False

    def calculate_indegrees(self):
        for v in self.vertices.values():
            v.info['indegree'] = 0
        for v in self.vertices.values():
            for i in v.neighbors:
                i.info['indegree'] += 1