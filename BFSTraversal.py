from collections import deque

class Solution:
    def levelOrder(self, root):
        # I use a queue to go through the tree level by level.
        # I process all nodes at the current level before moving to the next one.
        # I add each level to the result once all its nodes are processed.

        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level = []

            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result


# Time Complexity: O(n) - Each node is visited once.
# Space Complexity: O(n) - The queue can hold up to n/2 nodes in a full binary tree.