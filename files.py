import csv

def save_as_csv(data_students, path):
    """Save the students data to a CSV file."""
    if not data_students:
        return "The students data is empty. Nothing to store.."
    
    with open(path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=["id", "name", "age", "program", "status"])
            writer.writeheader()
            writer.writerows(data_students)
    return f"Inventory stored in: {path}"

def load_csv(path):
    """Load students data from a CSV file, validating each row.."""
    student_data_loaded = []
    errors = 0
    
    try:
        with open(path, 'r', encoding='utf-8') as files:
            reader = csv.DictReader(files)
            # Validate header
            if not all(col in reader.fieldnames for col in ["id", "name", "age", "program", "status"]):
                raise ValueError("Invalid header.")
            
            for fila in reader:
                try:
                    # Validate exactly 5 columns and data types
                    s_id = int(fila["id"])
                    name = fila["name"].strip()
                    age = int(fila["age"])
                    program = fila["program"].strip()
                    status = fila["status"].strip()
                    
                    if age < 0 or s_id < 0: raise ValueError("Invalid valeu in program or age")
                    
                    student_data_loaded.append({
                        "id":s_id, "name": name, "age": age, "program": program, "status": status
                    })
                except (ValueError, KeyError):
                    errors += 1
        return student_data_loaded, errors
    except FileNotFoundError:
        return None, "Not found."
    except Exception as error:
        return None, f"Error al cargar: {error}"