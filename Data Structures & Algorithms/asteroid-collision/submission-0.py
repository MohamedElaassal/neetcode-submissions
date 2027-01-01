class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for s in asteroids:
            while (
                stack and stack[-1] > 0 and s < 0
            ):
                diff = stack[-1] + s

                if diff > 0:
                    s = 0
                elif diff < 0:
                    stack.pop()
                else:
                    s = 0
                    stack.pop()

            if s:
                stack.append(s)            
        return stack