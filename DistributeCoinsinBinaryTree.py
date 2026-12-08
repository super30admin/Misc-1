class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        moves = 0

        def dfs(node):
            nonlocal moves

            if not node:
                return 0

            # Find how many extra or missing coins come from each child
            left = dfs(node.left)
            right = dfs(node.right)

            # Every extra or missing coin requires one move across an edge
            moves += abs(left) + abs(right)

            # Return the extra coins this subtree can send to its parent
            return node.val + left + right - 1

        dfs(root)
        return moves

# I use DFS to visit every node, starting from the bottom of the tree.
# Each node should have exactly one coin, so I calculate its extra or missing coins.
# The left and right children return their remaining coin balances to the current node.
# Every extra or missing coin must cross one edge, so I add the absolute balances to moves.
# Finally, I pass the current node's remaining balance to its parent until the whole tree is processed.
# Time Complexity: O(n) - We visit every node once.
# Space Complexity: O(h) - Recursion stack, where h is the tree height.