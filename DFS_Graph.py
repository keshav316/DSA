def dfs(node, n, adj, result, visited):
    
    visited[node]=1
    
    result.append(node)
    for ne in adj[node]:
        if visited[ne] == 0:
            dfs(ne, n , adj, result, visited)
    return result

result = []
n = 8
visited = [0]*(n+1)
adj = [[], [2, 4], [1, 3, 6], [2], [1, 5, 7], [4, 8], [2], [4, 8], [5, 7]]
print(dfs(1, n, adj, result, visited))