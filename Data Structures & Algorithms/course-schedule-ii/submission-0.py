class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        in_node_map = defaultdict(int)
        course_map = {}
        for i in range(numCourses):
            course_map[i] = []
            in_node_map[i] = 0

        for course, prereq in prerequisites:
            course_map[prereq].append(course)
            in_node_map[course] += 1
        
        
        queue = deque()
        for i in range(numCourses):
            if in_node_map[i] == 0:
                queue.append(i)
        
        if len(queue) == 0:
            return []

        res = []
        visited = set()
        while(queue):
            level = len(queue)
            for i in range(level):
                currCourse = queue.popleft()
                visited.add(currCourse)
                res.append(currCourse)
                for neighbor in course_map[currCourse]:
                    if neighbor in visited:
                        continue
                    in_node_map[neighbor] -= 1
                    if in_node_map[neighbor] == 0:
                        queue.append(neighbor)
        
        if sum(in_node_map.values()) == 0:
            return res
        return []
        

