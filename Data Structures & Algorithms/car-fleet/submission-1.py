class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = [[p,s] for p,s in zip(position, speed)] 
        sorted_cars = sorted(cars, key = lambda car: car[0], reverse=True)

        stack = []
        time = 0
        for i in range(len(sorted_cars)):
            time = (target - sorted_cars[i][0]) / sorted_cars[i][1] 
            if not stack or time > stack[-1]:
                stack.append(time)
        print("stack : ",stack)
        return len(stack)       