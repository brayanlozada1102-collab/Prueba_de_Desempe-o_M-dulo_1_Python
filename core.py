def validate_inputs(type : type, message:str, is_number:bool= False) -> str | float | int :
    """
    Validate the inputs to ensure they are in the correct format
    If it's a number, set the last argument to true.
    """
    warning = ""
    while message:
        try:
            a = type(input(f"Enter {message}{warning}: "))
            if is_number:
                if a <= 0:
                    print("Enter a positive number")
                    warning = " positive"
                    continue
            return a
        except:
            print(f"Enter a valid {'number' if is_number else 'letter'}")
            warning = " again"
            
def student_register(id: int,student_name: str,age: int,program: str,status: str,data_student: list):
    """
    function that records data in a list using dictionaries
    """
    update = {
            "id":id,
            "name":student_name,
            "age" : age,
            "program":program,
            "status" : status,
            
         }
    data_student.append(update)
    print(f"The Student {student_name} successfully registered!")
    return data_student

def show_summary(data_student: list) -> list :
    """
    This function displays the list contents
    """
    print("-----Students data-----")
    for i in data_student:
        print(f"Student ID: {i['id']}\nName: {i['name']} \nStudent age: {i['age']} \nProgram: {i['program']}\nStatus: {i['status']}")
        print("---------------------")
def search_student(data_students, name):
    """Searches by name and returns it. If it does not exist, it returns None."""
    for student in data_students:
        if student["name"].lower() == name.lower():
            return student
    return None
def update_student(data_students, name, status1, new_age=None, new_program=None):
    """Update data of an existing student."""
    student = search_student(data_students, name)
    if student:
        if new_age is not None: student["age"] = new_age
        if new_program is not None: student["program"] = new_program
        student["status"] = status1
        return True
    return False
def delete_student(data_students, name):
    """Remove a student from the data_students by name."""
    student_to_delete = search_student(data_students, name)
    if student_to_delete:
        data_students.remove(student_to_delete)
        return True
    return False
