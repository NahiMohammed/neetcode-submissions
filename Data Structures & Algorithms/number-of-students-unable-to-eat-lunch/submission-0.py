class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q_sand = deque(sandwiches)
        q_students = deque(students)
        while q_sand and q_sand[0] in q_students :
            while q_students[0] !=q_sand[0] :
                q_students.append(q_students.popleft())
            q_students.popleft()
            q_sand.popleft()
        return len(q_sand)
            
        

        students =[1,1,1]
        sandwi  = [0,1,1]