"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    students = {}

    students["Aisha"] = 95
    students["John"] = 88
    students["Mary"] = 92
    students["David"] = 85
    students["Sarah"] = 90


    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")
    print("Added five students and their grades:")
    print(students)

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")
    print("Looking up student grades:")
    print("Aisha's grade:", students["Aisha"])
    print("Mary's grade:", students["Mary"])
    

   

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")
    print("Before updating:")
    print(students)

    students["John"] = 93

    print("After updating John's grade:")
    print(students)

   
    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")
    print("Before deleting:")
    print(students)

    del students["David"]

    print("After deleting David:")
    print(students)


    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")
    print("Looking up a missing student:")
    print(students.get("Michael", "Student not found"))

    print("Trying to delete a missing student:")
    print(students.pop("Michael", "Student not found"))

    empty_students = {}

    print("Checking an empty dictionary:")
    print(empty_students)

    if not empty_students:
        print("The dictionary is empty.")


                       



if __name__ == "__main__":
    main()
