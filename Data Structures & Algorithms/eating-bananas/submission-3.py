class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        k = max(piles) # set k to the max amount of bananas

        while l <= r: # search from 1 ..to.. max(piles), all possible k values
            mid = (l + r) // 2
            current_hour = 0 
            for j in range(len(piles)): # iterate through piles... O(n)
                current_hour += math.ceil(piles[j] / mid)
            if current_hour <= h:
                k = min(k, mid)
                r = mid - 1
            else:
                l = mid + 1
        return k
            