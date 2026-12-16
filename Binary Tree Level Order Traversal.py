#Problem 1

# Create a queue and push the root.
# While the queue is not empty: Create an empty list level.
#                               Repeat qLen times:
#                               Pop a node from the queue.
#                               Add its value to row.
#                               Push its left and right children if they exist.
# Append row to the level list.
# Return the levels list containing all rows.


#T: O(n)
#S: O(n)

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        q = collections.deque()
        level = []

        if root:
            q.append(root)

        while len(q) > 0:
            row = []
            for i in range(len(q)):
                curr = q.popleft()
                row.append(curr.val)

                if curr.left:
                    q.append(curr.left)

                if curr.right:
                    q.append(curr.right)

            level.append(row)

        return level