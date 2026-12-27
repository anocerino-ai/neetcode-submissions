import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        min_heap = []
        for num, freq in frequency.items():
            if len(min_heap) == k  :
                heapq.heappush(min_heap, (freq, num))
                heapq.heappop(min_heap)
            else:
                heapq.heappush(min_heap, (freq, num))

        
        
        return [value for _, value in min_heap]
        
        