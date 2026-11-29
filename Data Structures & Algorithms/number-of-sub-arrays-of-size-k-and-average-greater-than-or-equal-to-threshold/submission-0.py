class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        subarrays = 0
        l = r = 0
        curr_sum = 0

        for r, num in enumerate(arr):
            curr_sum += num

            if r >= k - 1:
                if curr_sum / k >= threshold:
                    subarrays += 1
                curr_sum -= arr[l]
                l += 1

        return subarrays