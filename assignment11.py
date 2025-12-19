# Requirements:
# Helper Function: enroll_student(student_db, course_db, student_id, course_code)
def  enroll_student(student_db, course_db, student_id, course_code):
    # Logic (Strict Order):
    # # Database Checks: If student_id not in student_db OR course_code not in course_db, raise KeyError (“Record not found”).
    if student_id not in student_db or course_code not in course_db:
        raise KeyError("Record not found")
    # Already Enrolled: If course_code is already in the student’s "current_courses" list, raise ValueError (“Already enrolled”).
    student = student_db[student_id]
    course = course_db[course_code]
    if course_code in student["current_courses"]:
        raise ValueError("Already enrolled")
    # Prerequisite Check: Look up the "prereq" for the course.
    prereq=course["prereq"]
        # If the course has a prereq (not None), check if that prereq exists in the student’s "passed_courses" list.
    if not prereq==None:
        if prereq not in student["passed_courses"]:
        # If not, raise ValueError (f”Missing Prereq: {prereq_name}”).
            raise ValueError(f"missing Prereq:{prereq}")
# Action: Append course_code to the student’s "current_courses".
    student["current_courses"].append(course_code)
    return True
# Return: True.
def process_enrollments(student_db, course_db, request_list):
    result={}
    failed=[]
    succesful=[]
    for student_id,course_code in request_list:
        # Error Handling: Catch errors.
        try:
            enroll_student(student_db, course_db, student_id, course_code)
            succesful.append(student_id)
        except (KeyError,ValueError) as e:
            print(f"Enrollment failed for {student_id} in {course_code}: {e}")
            failed.append(student_id)
    result["succesful"]=succesful
    result["failed"]=failed
    return result
# Return: A dictionary: {"successful": [list of student_ids], "failed": [list of student_ids]}.
# Testing Inputs:

courses = {
    "CS101": {"prereq": None},
    "CS102": {"prereq": "CS101"}
}

students = {
    "Alice": {"passed_courses": ["CS101"], "current_courses": []},
    "Bob":   {"passed_courses": [],        "current_courses": []}
}

requests = [
    ("Alice", "CS102"),
    ("Bob", "CS102"),   
    ("Charlie", "CS101"), 
    ("Alice", "CS102")  
]
output=process_enrollments(courses,students,requests)
print(output)