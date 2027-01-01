class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # map from course to it's prereqs
        preMap = {i : [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        res = []

        visiting = set()
        scheduled = set()

        # function to satisfy the prereqs of a course and add them to a schedule
        def dfs(course):
            if course in visiting:
                return False

            if preMap[course] == []:
                if course not in scheduled:
                    res.append(course)
                    scheduled.add(course)
                return True

            visiting.add(course)
            for c in preMap[course]:
                if not dfs(c):
                    return False
            visiting.remove(course)
            preMap[course] = []
            res.append(course)
            scheduled.add(course)
            return True

        # create a schedule for all courses
        for course in range(numCourses):
            if not dfs(course):
                return []
        
        return res