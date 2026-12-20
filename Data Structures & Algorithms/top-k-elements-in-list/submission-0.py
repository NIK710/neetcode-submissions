class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}
        heap = []
        heapq.heapify(heap)

        for i in nums:
            if i in hm:
                hm[i] += 1
            else:
                hm[i] = 1

        for i in hm:
            heapq.heappush(heap, [hm[i], i])
            if(len(heap)>k):
                heapq.heappop(heap)

        output = []
        for i in range(k):
            res = heapq.heappop(heap)
            output.append(res[1])

        return output

        
        
    