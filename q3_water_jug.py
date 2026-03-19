from collections import deque

# Capacities of the two jugs
JUG1_CAP, JUG2_CAP = 4, 3
GOAL = 2

def get_successors(state):
    """Generates all possible valid moves from the current state."""
    j1, j2 = state
    successors = []
    
    # 1. Fill Jug 1
    successors.append((JUG1_CAP, j2))
    # 2. Fill Jug 2
    successors.append((j1, JUG2_CAP))
    # 3. Empty Jug 1
    successors.append((0, j2))
    # 4. Empty Jug 2
    successors.append((j1, 0))
    # 5. Pour Jug 1 -> Jug 2
    pour_to_2 = min(j1, JUG2_CAP - j2)
    successors.append((j1 - pour_to_2, j2 + pour_to_2))
    # 6. Pour Jug 2 -> Jug 1
    pour_to_1 = min(j2, JUG1_CAP - j1)
    successors.append((j1 + pour_to_1, j2 - pour_to_1))
    
    # Return unique valid states
    return [s for s in successors if s != state]

def bfs_water_jug():
    start_state = (0, 0)
    queue = deque([(start_state, [])])
    visited = set([start_state])
    nodes_explored = 0

    while queue:
        state, path = queue.popleft()
        nodes_explored += 1
        
        if state[0] == GOAL:
            return path + [state], nodes_explored
            
        for next_state in get_successors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [state]))
    return None, nodes_explored

def dfs_water_jug():
    start_state = (0, 0)
    stack = [(start_state, [])]
    visited = set([start_state])
    nodes_explored = 0

    while stack:
        state, path = stack.pop()
        nodes_explored += 1
        
        if state[0] == GOAL:
            return path + [state], nodes_explored
            
        for next_state in get_successors(state): # Iterating yields different path depending on order
            if next_state not in visited:
                visited.add(next_state)
                stack.append((next_state, path + [state]))
    return None, nodes_explored

if __name__ == "__main__":
    print("--- Solving Water Jug Problem ---")
    
    bfs_path, bfs_nodes = bfs_water_jug()
    print(f"\nBFS Performance: Explored {bfs_nodes} nodes.")
    print(f"BFS Path: {bfs_path}")
    
    # Resetting state for fair DFS comparison, though order of successors dictates DFS depth
    dfs_path, dfs_nodes = dfs_water_jug()
    print(f"\nDFS Performance: Explored {dfs_nodes} nodes.")
    print(f"DFS Path: {dfs_path}")
