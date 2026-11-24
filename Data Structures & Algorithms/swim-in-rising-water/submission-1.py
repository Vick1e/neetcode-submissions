class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        heap = [(grid[0][0], 0,0)]

        visited = {(0,0)}
        time = 0

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while heap:
            h, r, c = heapq.heappop(heap)

            time = max(time,h)

            if r ==n-1 and c == n-1:
                return time


            for dr,dc in directions:

                nr = r+dr
                nc = c+dc

                if 0 <= nr <n and 0 <= nc < n and (nr,nc) not in visited:
                    visited.add((nr,nc))

                    nb_h = h=grid[nr][nc]


                    heapq.heappush(heap,(nb_h,nr,nc))

        return -1