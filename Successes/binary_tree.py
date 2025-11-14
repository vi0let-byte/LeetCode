"""
112. Path Sum
(Difficulty: Easy)
Given the root of a binary tree and an integer targetSum, return true if the tree has a
root-to-leaf path such that adding up all the values along the path equals targetSum.
A leaf is a node with no children.
"""

from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    """Definition for a binary tree node."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        """Time: 30 minutes"""
        if root is None:
            return False
        if root.left is None and root.right is None:
            return targetSum == root.val
        new_targ = targetSum - root.val
        return self.hasPathSum(root.left, new_targ) or self.hasPathSum(
            root.right, new_targ
        )
