class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjMatrix = defaultdict(list)
        in_node_map = defaultdict(int)
        for course, prereq in prerequisites:
            adjMatrix[prereq].append(course)
            in_node_map[course] += 1

        
        queue = deque()
        for i in range(numCourses):
            if in_node_map[i] == 0:
                queue.append(i)
        
        if len(queue) == 0:
            return False
        
        taken = 0
        while queue:
            level = len(queue)
            for _ in range(level):
                course = queue.popleft()
                taken += 1
                for neighbor in adjMatrix[course]:
                    in_node_map[neighbor] -= 1
                    if in_node_map[neighbor] == 0:
                        queue.append(neighbor)
        
        return taken == numCourses


