class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # [1,1,2,3,6,6,10] - non decreasing order
        #        | |
        # return [ index1, index 2]
        # REQ.
        # 1. index1 != index2
        # 2. numbers[index1] + numbers[index2] == target
        # 3. ADDITIONAL - suppose there will be always 1 valid solution

        n = len(numbers)
        # if n <= 2:
        #     return 
        left_ptr = 0
        right_ptr = n - 1 
        while left_ptr != right_ptr:
            sum_val = numbers[left_ptr] + numbers[right_ptr]
            if  sum_val == target:
                return[left_ptr +1, right_ptr+1]
            if sum_val > target:
                right_ptr -= 1
            else:
                left_ptr += 1

         