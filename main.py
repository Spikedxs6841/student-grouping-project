import csv
import os
import sys


# --- HELPER FUNCTIONS ---
def parse_manifest(manifest_path):
    """Reads the manifest file and returns a dictionary of resolved file paths."""
    base_dir = os.path.dirname(os.path.abspath(manifest_path))
    file_paths = {}

    with open(manifest_path, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            # Skip empty lines or comments
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, filename = line.split("=", 1)
                full_path = os.path.join(base_dir, filename.strip())
                file_paths[key.strip()] = full_path

    return file_paths


def load_csv(filename):
    with open(filename, mode="r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save_csv(filename, fieldnames, rows):
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# --- MAIN WORKFLOW ---
def main():
    # 0. Strictly check for 1 input manifest and 1 output file
    if len(sys.argv) != 3:
        print("Usage: python main.py <input_manifest.txt> <output.csv>")
        sys.exit(1)

    manifest_file = sys.argv[1]
    output_file = sys.argv[2]

    # Resolve paths to student.csv and class.csv
    if not os.path.exists(manifest_file):
        print(f"Error: Manifest file not found at {manifest_file}")
        sys.exit(1)

    paths = parse_manifest(manifest_file)
    student_csv = paths.get("students")
    class_csv = paths.get("classes")

    # Verify both CSV files exist before opening
    if not student_csv or not os.path.exists(student_csv):
        print(f"Error: Student file not found at {student_csv}")
        sys.exit(1)
    if not class_csv or not os.path.exists(class_csv):
        print(f"Error: Class file not found at {class_csv}")
        sys.exit(1)

    # Load data from CSVs
    students = load_csv(student_csv)
    courses = load_csv(class_csv)

    student_headers = list(students[0].keys()) if students else []

    # Step 1: Student enters their SID
    sid = input("Enter your SID: ").strip()

    current_student = None
    for s in students:
        if s["sid"] == sid:
            current_student = s
            break

    if not current_student:
        print("SID not found!")
        sys.exit(1)

    # Main loop for Step 2, Step 3, 3-1, 3-2, and Step 4
    while True:
        # Step 2: List out attributes of the student
        print("\n--- Your Current Attributes ---")
        for key, value in current_student.items():
            print(f"{key}: {value}")

        # Step 3: Student chooses next action
        print("\nWhat would you like to do?")
        print("1. Edit my attributes")
        print("2. Choose a course for cosine similarity check")
        choice = input("Enter 1 or 2: ").strip()

        if choice == "1":
            # Step 3-1: Student re-enters all attributes
            print("\n--- Re-enter Your Attributes ---")
            for key in student_headers:
                if key == "sid":
                    continue
                current_student[key] = input(f"Enter new {key}: ").strip()

            # Save updates back to the resolved student.csv path
            save_csv(student_csv, student_headers, students)
            print("Attributes updated!")
            # Loops back to Step 2

        elif choice == "2":
            # Step 3-2: Student chooses which specific course to check
            enrolled_courses = [
                row["course_id"] for row in courses if row["sid"] == sid
            ]

            if not enrolled_courses:
                print("\nYou are not enrolled in any courses in class.csv.")
                continue

            print("\n--- Your Enrolled Courses ---")
            for idx, course in enumerate(enrolled_courses, start=1):
                print(f"{idx}. {course}")

            course_choice = input(
                "Enter the number of the course you want to select: "
            ).strip()

            if not course_choice.isdigit() or not (
                1 <= int(course_choice) <= len(enrolled_courses)
            ):
                print("Invalid course selection. Returning to menu.")
                continue

            selected_course = enrolled_courses[int(course_choice) - 1]
            print(f"\nSelected course: {selected_course}")

            # Step 4: Do cosine similarity check (placeholder) and output
            classmates = [
                row["sid"]
                for row in courses
                if row["course_id"] == selected_course and row["sid"] != sid
            ]
            print(f"[Placeholder] Comparing {sid} against classmates: {classmates}")

            dummy_results = [
                {
                    "course_id": selected_course,
                    "sid": classmate_sid,
                    "similarity_score": "0.00",
                }
                for classmate_sid in classmates
            ]

            save_csv(
                output_file,
                ["course_id", "sid", "similarity_score"],
                dummy_results,
            )
            print(f"Results saved to {output_file}. Exiting program.")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
