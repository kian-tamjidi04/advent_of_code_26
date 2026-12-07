from collections import defaultdict, deque

with open("data.txt") as file:
  data = file.read().splitlines()

def bfs(graph, start):
  dist = {start:0}
  q = deque([start])

  while q:
    node = q.popleft()
    for connectedNode in graph[node]:
      if connectedNode not in dist:
        dist[connectedNode] = dist[node] + 1
        q.append(connectedNode)

  return dist

graph = defaultdict(set)

for l in data:
  main, connected = l.split("-")

  # Create a bidirectional graph
  for x in connected.split(","):
    graph[main].add(x)
    graph[x].add(main)

corners = [x for x in graph if len(graph[x]) == 2]
maps = []

for corner in corners:
  maps.append(bfs(graph, corner))

for light in graph:
  dists = [m[light] for m in maps]
  if len(set(dists)) == 1:
    print(light)