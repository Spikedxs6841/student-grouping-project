import csv
import os
import sys


# --- GROUP MATE'S COSINE SIMILARITY FUNCTIONS ---
def dotproduct(a, b):
    s = 0
    for i in range(0, len(a)):
        s = s + a[i] * b[i]
    return s


def norm(a):
    s = 0
    for i in range(0, len(a)):
        s = s + a[i] ** 2
    s = s**0.5
    return s


def cosine_similarity_function(a, b):
    dp = dotproduct(a, b)
    na = norm(a)
    nb = norm(b)
    if na == 0 or nb == 0:  # Safety check to avoid ZeroDivisionError
        return 0.0
    s = dp / (na * nb)
    return s


# --- HELPER FUNCTIONS ---
def parse_manifest(manifest_path):
    """Reads the manifest file and returns a dictionary of resolved file paths."""
    base_dir = os.path.dirname(os.path.abspath(manifest_path))
    file_paths = {}

    with open(manifest_path, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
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


def extract_vector(student_dict, feature_columns):
    """Converts a student's numeric attributes into a list of floats."""
    return [float(student_dict[col]) for col in feature_columns]


# --- MAIN WORKFLOW ---
def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <input_manifest.txt> <output.csv>")
        sys.exit(1)

    manifest_file = sys.argv[1]
    output_file = sys.argv[2]

    if not os.path.exists(manifest_file):
        print(f"Error: Manifest file not found at {manifest_file}")
        sys.exit(1)

    paths = parse_manifest(manifest_file)
    student_csv = paths.get("students")
    # Supports either 'courses=course.csv' or 'classes=course.csv' in input.txt
    course_csv = paths.get("courses") or paths.get("classes")

    if not student_csv or not os.path.exists(student_csv):
        print(f"Error: Student file not found at {student_csv}")
        sys.exit(1)
    if not course_csv or not os.path.exists(course_csv):
        print(f"Error: Course file not found at {course_csv}")
        sys.exit(1)

    students = load_csv(student_csv)
    courses = load_csv(course_csv)

    student_headers = list(students[0].keys()) if students else []
    # Columns used for similarity math (excludes non-numeric identifiers like sid/name)
    ignore_cols = {"sid", "name"}
    feature_columns = [col for col in student_headers if col.lower() not in ignore_cols]

    # Lookup dictionary for fast student retrieval by SID
    student_map = {s["sid"]: s for s in students}

    # Step 1: Student enters their SID
    sid = input("Enter your SID: ").strip()
    if sid not in student_map:
        print("SID not found!")
        sys.exit(1)

    current_student = student_map[sid]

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

            save_csv(student_csv, student_headers, students)
            print("Attributes updated!")

        elif choice == "2":
            # Step 3-2: Student chooses which specific course to check
            enrolled_courses = [
                row["course_id"] for row in courses if row["sid"] == sid
            ]

            if not enrolled_courses:
                print("\nYou are not enrolled in any courses in course.csv.")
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
            print(f"\nCalculating similarity for course: {selected_course}...")

            # Step 4: Calculate cosine similarity against classmates
            my_vector = extract_vector(current_student, feature_columns)
            results = []

            for row in courses:
                if row["course_id"] == selected_course and row["sid"] != sid:
                    classmate_sid = row["sid"]
                    if classmate_sid in student_map:
                        classmate = student_map[classmate_sid]
                        their_vector = extract_vector(classmate, feature_columns)
                        score = cosine_similarity_function(my_vector, their_vector)
                        results.append(
                            {
                                "course_id": selected_course,
                                "sid": classmate_sid,
                                "name": classmate.get("name", ""),
                                "similarity_score": round(score, 4),
                            }
                        )

            # Sort results from highest similarity score to lowest
            results.sort(key=lambda item: item["similarity_score"], reverse=True)

            # Write results to output.csv
            output_headers = ["course_id", "sid", "name", "similarity_score"]
            save_csv(output_file, output_headers, results)

            print(f"\nResults saved to {output_file} (Highest to Lowest):")
            for r in results:
                print(f"SID: {r['sid']} | Name: {r['name']} | Score: {r['similarity_score']}")

            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
