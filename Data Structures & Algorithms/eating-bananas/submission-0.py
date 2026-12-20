class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        min_speed = 1
        max_speed = max(piles)

        while(min_speed < max_speed):
            total_time = 0
            mid = (min_speed + max_speed) // 2

            for num in piles:
                total_time += math.ceil(float(num) / mid)

            if total_time <= h:
                max_speed = mid
            else:
                min_speed = mid + 1

        return min_speed
        