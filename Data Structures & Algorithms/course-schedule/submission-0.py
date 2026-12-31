class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        completed = set()

        courseMap = {i : [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            courseMap[course].append(prereq)

        exploring = set()

        def dfs(course):
            if course in exploring:
                return False

            if courseMap[course] == []:
                return True

            exploring.add(course)
            for prereq in courseMap[course]:
                if not dfs(prereq):
                    return False
            courseMap[course] = []
            exploring.remove(course)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
        