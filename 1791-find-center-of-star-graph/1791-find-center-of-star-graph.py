class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        """
        Find the center node of a star graph.
      
        In a star graph, the center node is connected to all other nodes.
        Since we have at least 2 edges, the center must appear in both edges.
      
        Args:
            edges: List of edges where each edge is [u, v] representing a connection
      
        Returns:
            The center node of the star graph
        """
        # Check if the first node of the first edge appears in the second edge
        # If yes, it's the center; otherwise, the second node of the first edge is the center
        if edges[0][0] in edges[1]:
            return edges[0][0]
        else:
            return edges[0][1]
