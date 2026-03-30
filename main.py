from core import validate_inputs, student_register, show_summary, search_student, update_student, delete_student
from files import save_as_csv, load_csv

students_data = []

def main(students_data):
    
    #This is the introduction message
    print("--- Students data program ---")
    student_id = 0
    #We run the program In a while loop, so the program only stop when we decide.  
    option = ":)"
    while option != "0" :
        #This is the menu options.
        print("\n1. Register Student \n2. View Students \n3. Search by name \n4. Update Student \n5. Delete Student \n6. Save as .csv  \n7. Load .csv \n0. Exit")
        option = input("Select a option: ")
        
        
        if option == "1":
            #The first option is to create a new user in the user database.
            student_id += 1
            student_name_validated = validate_inputs(str, "student name")
            grade_or_program = validate_inputs(str, "grade/program")
            student_age = validate_inputs(int,"student age",True)
            studentstatus = input("Is the student active?(press any bottom for yes/else press enter)? ")
            studentstatus = "active" if studentstatus else "inactive"
        
                
            students_data = student_register(student_id,student_name_validated,student_age,grade_or_program,studentstatus,students_data)

        elif option == "2":
            if not students_data:
                print("Error: Need students data first.")
                continue
            #This is the function to show a students in database.
            show_summary(students_data)
            
        elif option == "3" :
            if not students_data:
                print("Error: Need students first.")
                continue
            name = validate_inputs(str, "name to search")
            product = search_student(students_data, name)
            print(product if product else "Not found.")
        
        elif option == "4" :
            if not students_data:
                print("Error: Need students first.")
                continue
            #This is the function to update info about the students.
            name_to_update = validate_inputs(str, "name to update")
            newage = validate_inputs(int,"new age (0 to skip)",True)
            newprogram = validate_inputs(str,"new program (0 to skip)")
            studentstatus = input("Is the student active now?(press any bottom for yes/else press enter)? ")
            studentstatus = "active" if studentstatus else "inactive"
            if update_student(students_data, name_to_update, studentstatus, newage if newage > 0 else None, newprogram if newprogram != "0" else None):
                print("Update.")
            else: print("Not found.")            
        
        elif option == "5" :
            if not students_data:
                print("Error: Need students first.")
                continue
            #This is the function delete students from the database.   
            deletename = validate_inputs(str, "name to delete")
            if delete_student(students_data, deletename): 
                print("Deleted.")
            else: print("Not found.")

        
        elif option == "6" :
            #This is the function save the info students in a csv file.
            path = validate_inputs(str,"File path (e.g., data.csv): ")
            msg = save_as_csv(students_data, path)
            print(msg)

        elif option == "7" :
            #This is the function load the info students in a local list.
            path = validate_inputs(str,"Route to load: ")
            studentdata, error = load_csv(path)
            if studentdata is not None:
                op_c = input("Overwrite current students? (Y/N):").upper()
                if op_c == "Y":
                    students_data = studentdata
                    print("Replaced Students.")
                else:
                    # Merge: add quantities, update price
                    for new_product in studentdata:
                        old_product = search_student(students_data, new_product["id"])
                        if old_product:
                            old_product["program"] = new_product["program"]
                            old_product["age"] = new_product["age"]
                            old_product["status"] = new_product["status"]
                        else:
                            students_data.append (new_product)
                    print("Merged students.")
                print(f"Load complete. Invalid rows skipped.: {error}")
                new_w_id = max(students_data, key=lambda s: s["id"])
                student_id = new_w_id["id"]
                
            else: print(error)

        elif option == "0" :   
            print("Program completed, thank you.")

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main(students_data)
