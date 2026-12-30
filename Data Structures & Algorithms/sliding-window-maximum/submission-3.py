class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()
        l = r = 0

        while r < len(nums):

            # Remove smaller candidates from the back
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            # Insert the incoming element's index
            q.append(r)

            # Remove an expired element from the front
            if l > q[0]:
                q.popleft()

            # Once the window is full
            if r -l +1 >= k:
                output.append(nums[q[0]])
                l += 1

            r += 1

        return output