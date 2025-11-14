"""
1584. Min Cost to Connect All Points
(Difficulty: Medium)
You are given an array points representing integer coordinates of some points on a 2D-plane, where points[i] = [xi, yi].

The cost of connecting two points [xi, yi] and [xj, yj] is the manhattan distance between them: |xi - xj| + |yi - yj|, where |val| denotes the absolute value of val.

Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.
"""

from typing import List
import heapq


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        """Time: 1 hour (thanks Grant because my brain is mush rn)"""

        edges = []
        for i in range(len(points) - 1):
            for j in range(i + 1, len(points)):
                cost = abs(points[i][0] - points[j][0]) + abs(
                    points[i][1] - points[j][1]
                )
                edges.append((cost, (i, j)))
        nodes = [False] * len(points)  # learned something new today! broadcasting
        nodes[0] = True
        cost = 0
        for _ in range(len(points) - 1):
            candidates = []
            for weight, (a, b) in edges:
                if nodes[a] ^ nodes[b]:
                    heapq.heappush(
                        candidates, (weight, (a, b))
                    )  # edge with lowest weight on top
            (weight, (a, b)) = heapq.heappop(candidates)
            cost += weight
            nodes[a] = True
            nodes[b] = True
        return cost
