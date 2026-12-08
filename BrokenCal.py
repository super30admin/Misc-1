class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        operations = 0

        # Work backward from the target to reach the start value
        while target > startValue:
            # If target is odd, we cannot divide it, so add 1
            if target % 2 == 1:
                target += 1
            else:
                # If target is even, divide it by 2
                target //= 2

            operations += 1

        # If target is smaller, we can only increase it by 1
        return operations + (startValue - target)

# Time Complexity: O(log target) - We mostly divide the target by 2.
# Space Complexity: O(1) - We only use a few variables.
# Explanation:
# I start from the target and work backward instead of moving forward.
# If the target is odd, I add 1 because it cannot be divided evenly by 2.
# If the target is even, I divide it by 2 to get closer to the start value.
# I repeat this until the target becomes smaller than or equal to startValue.
# If it becomes smaller, I simply count how many increments are needed to reach startValue.
