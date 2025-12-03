"""
GradeBook Analyzer
Author: PALAKSHI KAPOOR
Date: 25/11/25
Description: CLI tool to input or load student marks, compute statistics, 
assign grades, and print formatted reports.
"""

import csv
import statistics

# --------------------------------------------------------
# Task 3: Statistical Analysis Functions
# --------------------------------------------------------

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    max_student = max(marks_dict, key=marks_dict.get)
    return max_student, marks_dict[max_student]

def find_min_score(marks_dict):
    min_student = min(marks_dict, key=marks_dict.get)
    return min_student, marks_dict[min_student]

# --------------------------------------------------------
# Task 4: Grade Assignment
# --------------------------------------------------------

def assign_grades(marks_dict):
    grades = {}
    for student, score in marks_dict.items():
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"
        grades[student] = grade
    return grades

def grade_distribution(grades_dict):
    distribution = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades_dict.values():
        distribution[g] += 1
    return distribution

# --------------------------------------------------------
# Task 2: Data Input Methods
# --------------------------------------------------------

def manual_entry():
    print("\nEnter student names and marks. Type 'done' to finish.")
    marks = {}

    while True:
        name = input("Student name: ").strip()
        if name.lower() == "done":
            break
        try:
            score = float(input(f"Enter marks for {name}: "))
            marks[name] = score
        except ValueError:
            print("Invalid score. Please enter a number.")
    return marks

def load_csv():
    filename = input("Enter CSV filename (e.g., students.csv): ")

    marks = {}
    try:
        with open(filename, newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) != 2:
                    continue
                name, score = row
                try:
                    marks[name] = float(score)
                except ValueError:
                    continue
    except FileNotFoundError:
        print("Error: File not found.")
    return marks

# --------------------------------------------------------
# Task 6: Output Table
# --------------------------------------------------------

def print_results_table(marks_dict, grades_dict):
    print("\nName\t\tMarks\tGrade")
    print("--------------------------------------")

    for name, score in marks_dict.items():
        print(f"{name:<12}\t{score:<6}\t{grades_dict[name]}")

# --------------------------------------------------------
# Task 5: Pass/Fail via List Comprehension
# --------------------------------------------------------

def pass_fail_lists(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed

# --------------------------------------------------------
# MAIN PROGRAM LOOP
# --------------------------------------------------------

def main():
    print("=======================================")
    print("      WELCOME TO GRADEBOOK ANALYZER     ")
    print("=======================================")

    while True:
        print("\nChoose Input Method:")
        print("1. Manual entry")
        print("2. Load from CSV")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            marks = manual_entry()
        elif choice == "2":
            marks = load_csv()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
            continue

        if not marks:
            print("No data available to analyze.")
            continue

        # ---- Statistics ----
        avg = calculate_average(marks)
        median = calculate_median(marks)
        max_name, max_score = find_max_score(marks)
        min_name, min_score = find_min_score(marks)

        print("\nSTATISTICAL SUMMARY")
        print("---------------------------")
        print(f"Average Score: {avg:.2f}")
        print(f"Median Score: {median:.2f}")
        print(f"Highest Score: {max_name} ({max_score})")
        print(f"Lowest Score: {min_name} ({min_score})")

        # ---- Grades ----
        grades = assign_grades(marks)
        distribution = grade_distribution(grades)

        print("\nGRADE DISTRIBUTION")
        print("---------------------------")
        for g, count in distribution.items():
            print(f"{g}: {count}")

        # ---- Pass/Fail ----
        passed, failed = pass_fail_lists(marks)

        print("\nPASS / FAIL SUMMARY")
        print("---------------------------")
        print(f"Passed ({len(passed)}): {passed}")
        print(f"Failed ({len(failed)}): {failed}")

        # ---- Table ----
        print_results_table(marks, grades)

        # Repeat?
        again = input("\nRun another analysis? (y/n): ").lower()
        if again != "y":
            print("Session ended. Goodbye!")
            break

# --------------------------------------------------------

if __name__ == "__main__":
    main()
