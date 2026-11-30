import csv
import os
import sys


# cosine similarity functions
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
    if na == 0 or nb == 0:  # prevent ZeroDivisionError
        return 0.0
    s = dp / (na * nb)
    return s


# input fuctions for the input file and csv files
def get_path(input_file): # convert contents in input.txt to dictionary, key is the name, value is the path
    file_paths = {}
    with open(input_file, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            key, filename = line.split("=")
            full_path = os.path.abspath(filename.strip())
            file_paths[key.strip()] = full_path
    return file_paths


def load_csv(filename): # read csv file and return content in a list, each item is a dictionary of a student's record
    with open(filename, mode="r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save_csv(filename, fieldnames, rows): # write csv file
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def get_attributes(student_dict, feature_columns): # get the attributes of the student in float number format
    return [float(student_dict[col]) for col in feature_columns]


# main code
def main():
    if len(sys.argv) != 3: # check command format
        print("Error: wrong command format")
        print("Use the format: python main.py <input.txt> <output.csv>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    if not os.path.exists(input_file): # check input file
        print(f"Error: Input file not found at {input_file}")
        sys.exit(1)

    # get the path of the files
    paths = get_path(input_file)
    student_csv = paths.get("students")
    course_csv = paths.get("courses")

    if not student_csv or not os.path.exists(student_csv): # check student file
        print(f"Error: Student file not found at {student_csv}")
        sys.exit(1)
    if not course_csv or not os.path.exists(course_csv): # check course file
        print(f"Error: Course file not found at {course_csv}")
        sys.exit(1)

    # get the content of the files
    students = load_csv(student_csv)
    courses = load_csv(course_csv)

    student_headers = list(students[0].keys())
    # filter out columns not used for the cosine similarity functions
    ignore_cols = {"sid", "name"}
    feature_columns = [col for col in student_headers if col not in ignore_cols]

    # turn the list of dictionary of "students" to a dictionary of dictionary of "student_map", where the sid of each student become the main key, for quick retrieval by sid
    student_map = {s["sid"]: s for s in students}

    # for student to enter their sid and check sid
    sid = input("Enter your SID: ").strip()
    if sid not in student_map:
        print("SID not found!")
        sys.exit(1)

    current_student = student_map[sid]

    # main loop for student to view their attributes, and do the comparing for the course they choose
    while True:
        # list out attributes of the student
        print("\n--- Your Current Attributes ---")
        for key, value in current_student.items():
            print(f"{key}: {value}")

        # student chooses next action
        print("\nWhat would you like to do?")
        print("1. Edit my attributes")
        print("2. Choose a course for cosine similarity comparing")
        choice = input("Enter 1 or 2: ").strip()

        if choice == "1":
            # student re-enters all attributes
            print("\n--- Re-enter Your Attributes ---")
            for key in student_headers:
                if key == "sid":
                    continue
                current_student[key] = input(f"Enter new {key}: ").strip()

            # save the re-entered attributes
            save_csv(student_csv, student_headers, students)
            print("Attributes updated!")

        elif choice == "2":
            # student chooses which specific course to do the comparing
            enrolled_courses = [row["course_id"] for row in courses if row["sid"] == sid]

            if not enrolled_courses:
                print("\nYou are not enrolled in any courses in course.csv.")
                continue

            print("\n--- Your Enrolled Courses ---")
            for idx, course in enumerate(enrolled_courses, start=1):
                print(f"{idx}. {course}")

            course_choice = input("Enter the number of the course you want to select: ").strip()

            if not course_choice.isdigit() or not (1 <= int(course_choice) <= len(enrolled_courses)):
                print("Invalid course selection. Returning to menu.")
                continue

            selected_course = enrolled_courses[int(course_choice) - 1]
            print(f"\nCalculating similarity for course: {selected_course}...")

            # calculate cosine similarity against classmates
            my_attributes = get_attributes(current_student, feature_columns)
            results = []

            for row in courses:
                if row["course_id"] == selected_course and row["sid"] != sid:
                    classmate_sid = row["sid"]
                    if classmate_sid in student_map:
                        classmate = student_map[classmate_sid]
                        their_attributes = get_attributes(classmate, feature_columns)
                        score = cosine_similarity_function(my_attributes, their_attributes)
                        results.append(
                            {
                                "course_id": selected_course,
                                "sid": classmate_sid,
                                "name": classmate.get("name", ""),
                                "similarity_score": round(score, 4),
                            }
                        )

            # sort results from highest similarity score to lowest
            results.sort(key=lambda item: item["similarity_score"], reverse=True)

            # write results to output.csv
            output_headers = ["course_id", "sid", "name", "similarity_score"]
            save_csv(output_file, output_headers, results)
            print(f"\nResults saved to {output_file} (Highest to Lowest):")

            # print results in terminal
            for r in results:
                print(f"SID: {r['sid']} | Name: {r['name']} | Score: {r['similarity_score']}")

            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
