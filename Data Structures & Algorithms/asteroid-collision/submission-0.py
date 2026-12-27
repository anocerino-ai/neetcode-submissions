class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        survived = []
        
        while len(asteroids) > 0:
            curr = asteroids.pop()
            
            if not survived:
                survived.append(curr)
            else:
                old = survived[-1]
                if curr > 0 and old < 0:
                    if abs(curr) > abs(old):
                        survived.pop() 
                        asteroids.append(curr) 
                    elif abs(curr) == abs(old):
                        survived.pop() 
                    else:
                        pass 
                else:
                    survived.append(curr)
        
        return survived[::-1]