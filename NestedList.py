class Solution:
    def depthSum(self, nestedList: List[NestedInteger]) -> int:

        def dfs(items, depth):
            total = 0

            for item in items:
                # If the item is an integer, multiply it by its current depth
                if item.isInteger():
                    total += item.getInteger() * depth
                else:
                    # If it is a list, go one level deeper
                    total += dfs(item.getList(), depth + 1)

            return total

        return dfs(nestedList, 1)

# I use DFS because the list can contain integers as well as other nested lists.
# I start with depth 1 because the outermost list is the first level.
# If I find an integer, I multiply its value by the current depth.
# If I find another list, I go inside it and increase the depth by 1.
# I keep adding these values and return the total after going through the entire list.

# Time Complexity: O(n) - We visit every nested integer and list once.
# Space Complexity: O(d) - Recursion stack, where d is the maximum nesting depth.