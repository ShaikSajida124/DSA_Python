class QueueUnderflowError(IndexError):pass
    
#Queue
class QueueNode:
  def __init__(self, data, next=None):
    self.data = data
    self.next = next

class Queue:
  def __init__(self):
    self.front = None
    self.rear = None
    self.size = 0

  def __len__(self):
    return self.size

  def is_empty(self):
    return self.front is None

  def enqueue(self, data):
    node = QueueNode(data)
    if self.is_empty():
      self.front = node
    else:
      self.rear.next = node
    self.rear = node
    self.size += 1

  def dequeue(self):
    if self.is_empty():
      raise QueueUnderflowError("Cannot delete an item; 'Queue' is empty")
    del_item = self.front.data
    if self.front == self.rear:
      self.front = self.rear = None
    else:
      self.front = self.front.next
    self.size -= 1
    return del_item


class Graph:
  def __init__(self, vertex_count):
    self.adj_list = {vertex:[] for vertex in range(vertex_count)}
    self.vertex_count = vertex_count

  def add_edge(self, u, v, weight=1):
    if u in self.adj_list and v in self.adj_list:
      if self.has_edge(u, v):
        return
      self.adj_list[u].append((v, weight))
      self.adj_list[v].append((u, weight))
    else:
      raise IndexError("Invalid vertex")

  def remove_edge(self, u, v):
    if u in self.adj_list and v in self.adj_list:
      adj_u = self.adj_list[u]
      adj_v = self.adj_list[v]
      for i in range(len(adj_u)):
        if adj_u[i][0] == v:
          adj_u.pop(i)
          break
      for i in range(len(adj_v)):
        if adj_v[i][0] == u:
          adj_v.pop(i)
          break
    else:
      raise IndexError('Invalid vertex')

  def has_edge(self, u, v):
    if u in self.adj_list and v in self.adj_list:
      for vertex, weight in self.adj_list[u]:
        if vertex == v:
          return True
      return False
    else:
      raise IndexError("Invalid vertex")

  def print_adj_list(self):
    for vertex, n in self.adj_list.items():
      print(f'v {vertex} : {n}')
      
  def bfs(self):
    visited = [False]*self.vertex_count
    self.bfs_helper(0, visited)
    for i in range(self.vertex_count):
      if not visited[i]:
        self.bfs_helper(i, visited)

  def bfs_helper(self, u, visited_vertices):
    queue = Queue()
    queue.enqueue(u)
    visited_vertices[u] = True
    while not queue.is_empty():
      current = queue.dequeue()
      print(current)
      for vertex, weight in self.adj_list[current]:
        if not visited_vertices[vertex]:
          visited_vertices[vertex] = True
          queue.enqueue(vertex)

  def dfs(self):
    visited = [False]*self.vertex_count
    self.dfs_helper(0, visited)
    for i in range(self.vertex_count):
      if not visited[i]:
        self.dfs_helper(i, visited)

  def dfs_helper(self, u, visited_vertices):
    print(u)
    visited_vertices[u] = True
    for vertex, weight in self.adj_list[u]:
      if not visited_vertices[vertex]:
        self.dfs_helper(vertex, visited_vertices)

g = Graph(4)
g.add_edge(0, 2, 10)
g.add_edge(1,2,5)
g.add_edge(2, 3, 11)
g.add_edge(0, 1, 4)
g.add_edge(1,2, 10)
g.print_adj_list()

