# Prueba_de_Desempeño_Modulo_1_Python
# Students Management System

A robust, modular Python-based tool for comprehensive student data control, featuring full CRUD operations, data validation, and CSV persistence.

## Description
This system manages students data (name, age, program and status) through a professional command-line interface. It focuses on data integrity through a centralized validation module and ensures long-term storage by allowing users to save and load data from external files.

## Features
* **Full CRUD Lifecycle:** Register (Create), View (Read), Search, Update, and Delete products dynamically.
* **Advanced Data Validation:** A unified `validate_inputs` function ensures all data types (int, float, str) are correct and prevents negative values.
* **Persistent Storage:** Export your data to `.csv` files and import them later with smart merging logic.
* **Smart Merging:** When loading files, the system can either overwrite the current session or merge data (updated student data).

## Project Structure
* `main.py`: The application's main entry point and user interaction loop.
* `core.py`: Core logic containing student data management functions (`validate_inputs`, `student_register`, `show_summary`, `search_student`, `update_student`, `delete_student`).
* `files.py`: Persistence layer handling. CSV input/output (`save_as_csv`, `load_csv`).
* `README.md`: Technical documentation and usage guide.

## Requirements
* Python 3.x.
* Ensure `core.py` and `files.py` are located in the same directory as `main.py`.

## Usage Instructions
1.  **Launch:** Run the application from the terminal: `python main.py`.
2.  **Register (1):** Provide the name, age, program and status. The system rejects negative values or non-numeric inputs.
3.  **Manage (2-5):** View the full summary, search for a specific student, update info (age, program and status), or delete an student.
5.  **Persistence (6-7):** * **Save:** Export current data to a `.csv` file.
    * **Load:** Import data from a file. Choose **'Y'** to overwrite or **'N'** to merge with the current data base (list).
6.  **Exit (0):** Safely close the program.

## Example Execution
```text

1. Register Student 
2. View Students 
3. Search by name 
4. Update Student 
5. Delete Student 
6. Save as .csv  
7. Load .csv 
0. Exit
Select a option: 1
Enter student name: carlitos
Enter grade/program: 11
Enter student age: 16
Is the student active?(press any bottom for yes/else press enter)? q
The Student carlitos successfully registered!

1. Register Student 
2. View Students 
3. Search by name 
4. Update Student 
5. Delete Student 
6. Save as .csv  
7. Load .csv 
0. Exit
Select a option: 2
-----Students data-----
Student ID: 1
Name: pedro sanchez 
Student age: 15 
Program: 10
Status: inactive
---------------------
Student ID: 6
Name: fajardo 
Student age: 16 
Program: 11
Status: inactive
---------------------
Student ID: 7
Name: carlitos 
Student age: 16 
Program: 11
Status: active
---------------------

1. Register Student 
2. View Students 
3. Search by name 
4. Update Student 
5. Delete Student 
6. Save as .csv  
7. Load .csv 
0. Exit
Select a option: 0
Program completed, thank you.
