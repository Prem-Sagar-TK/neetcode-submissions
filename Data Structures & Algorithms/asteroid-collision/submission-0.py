class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        result = []
        for i in asteroids:
            alive = True
            while alive and result and result[-1] > 0 and i < 0:
                j = result[-1]
                if -i > j:        # i wins: pop j, loop again with the new top
                    result.pop()
                elif -i == j:     # equal: pop j, i is gone too
                    result.pop()
                    alive = False
                else:             # j wins: i is gone
                    alive = False
            if alive:
                result.append(i)
        return result