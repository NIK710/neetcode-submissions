class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        heapq.heapify(distances)

        for i in points:
            dist = i[0]**2 + i[1]**2

            heapq.heappush(distances, [-dist, i])

            if len(distances) > k:
                heapq.heappop(distances)

        k_closest_points = []

        for i in distances:
            k_closest_points.append(i[1])

        return k_closest_points