"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited_nodes = {}
        
        def cloneNode(node: Optional['Node']):
            nonlocal visited_nodes

            if node in visited_nodes:
                return visited_nodes[node]

            new_node = Node(node.val)
            visited_nodes[node] = new_node

            for neighbor_node in node.neighbors:
                new_node.neighbors.append(cloneNode(neighbor_node))

            return new_node

        if node is None:
            return None
        if node.neighbors is None:
            return Node(node.val)

        return cloneNode(node)