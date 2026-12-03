class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        result = []
        queue = deque()
        left = 0

        for right in range(len(nums)):

            if queue and queue[0] < left:
                queue.popleft()

            while queue and nums[queue[-1]] <= nums[right]:
                queue.pop()

            queue.append(right)

            if right - left + 1==k:
                result.append(nums[queue[0]])

                left +=1

        return result
        