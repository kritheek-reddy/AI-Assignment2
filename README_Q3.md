# Q3: Uninformed Search - Breadth-First vs Depth-First Search

**Author:** Kritheek (Roll No: SE24UCSE040)  
**Institution:** Mahindra University  

## Problem Statement
Implemented the **Water Jug Problem** to compare uninformed search strategies.
* **Jug 1 Capacity:** 4 Gallons
* **Jug 2 Capacity:** 3 Gallons
* **Goal:** Measure exactly 2 Gallons in Jug 1.

## Performance Comparison
The implementation tracks the number of nodes (states) explored to find the goal state. 

* **Breadth-First Search (BFS):** Explores level by level. It guarantees the shortest path to the solution (optimal). Time complexity is $O(b^d)$, where $b$ is the branching factor and $d$ is the depth of the shallowest solution.
* **Depth-First Search (DFS):** Dives deep into a path before backtracking. It does not guarantee the shortest path and may explore many more or fewer nodes depending on the order of successor generation. Time complexity is $O(b^m)$, where $m$ is the maximum depth of the state space.

In our Python execution, you will notice BFS generally finds the optimal step-count sequence, while DFS might find a convoluted path but requires different memory constraints.

## How to Run
Execute the script to see the path taken and nodes explored by both algorithms:
`python q3_water_jug.py`
