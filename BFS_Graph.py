from collections import deque


def bfs(adj, n, start):
    q = deque()
    visited = [0] * (n+1)
    ans = []
    q.append(start)
    visited[start] = 1
    while len(q)!=0:
        e = q.popleft()
        ans.append(e)
        for node in adj[e]:
            if visited[node] == 0:
                q.append(node)
                visited[node] = 1
                
        
    return ans
    
    


n = 9
adjacency_list = [
    [],
    [2, 8],
    [1, 3, 4],
    [2],
    [2, 5],
    [4, 6],
    [5, 7],
    [6, 8],
    [1, 7, 9],
    [8],
]
print(bfs(adjacency_list, n, 1))