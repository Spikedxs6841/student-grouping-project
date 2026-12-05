import csv
import os
import sys
import ast              #for converting file content into list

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
def get_path(input_file): # convert contents in comparing_input.txt to dictionary, key is the name, value is the path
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

#functions

#file_start

def filecheck(a):
    if os.path.exists(a):
        return True
    else:
        return False
def fileread(a):
    with open(a,'r') as file:
        content=file.read()
    return content
def filewrite(a,b):
    with open(a,'a') as file:
        file.write("\n" + b)
def file_rewrite_or_create(a,b): #a is the file and b is the content
    with open(a,'w') as file:
        file.write(b)
def file_trans_list(a):
    content=fileread(a)
    content=ast.literal_eval(content)
    return content
#file_end

#start of question_mc
def question_mc(question,choice):  #both should be list
    allowed_ans = []
    for i in range(0, len(choice)):
        allowed_ans.append(str(i))
    print('----------------------------------------------------------------------------------------------------')
    for q in question:
        print(q)
    print('----------------------------------------------------------------------------------------------------')
    print('pick an option:')
    for c in choice:
        print(c)
    chosen_option=input('plz insert a number as your option:')
    while chosen_option not in allowed_ans:
        chosen_option = input('plz try again:')
    return chosen_option
#end of question_mc

#start of get from data
data=[]
def get_student_group_index_from_data(index):
    group_index=data[index][0][0]
    return group_index
def get_studentid_from_data(index):
    id=data[index][0][1]
    return id
def get_student_name_from_data(index):
    name=data[index][0][2]
    return name
def get_student_login_password_from_data(index):
    pw=data[index][1][0]
    return pw
def get_student_invite_password_from_data(index):
    pw=data[index][1][1]
    return pw
def get_student_preference_from_data(index):
    preference=data[index][2]
    return preference
#end of get from data

#end of function

#scale each attribute by its weight, then reuse cosine_similarity_function
def weighted_cosine_similarity(a, b, weights):
    weighted_a = []
    weighted_b = []
    for i in range(0, len(a)):
        weighted_a.append(a[i] * weights[i])
        weighted_b.append(b[i] * weights[i])
    return cosine_similarity_function(weighted_a, weighted_b)


# weighted similarity comparing + minimum score filter
def weighted_compare_course(current_student, selected_course, courses, student_map, feature_columns):
    sid = current_student["sid"]

    # 1. ask user for importance weight (1 to 3) for each attribute
    print("\n--- Set Importance Weights (1 = Low, 2 = Medium, 3 = High) ---")
    weights = []
    for i in range(0, len(feature_columns)):
        col_name = feature_columns[i]
        w = input("Weight for " + col_name + " (1, 2, or 3): ").strip()
        while w != "1" and w != "2" and w != "3":
            print("Invalid input! Please enter 1, 2, or 3.")
            w = input("Weight for " + col_name + " (1, 2, or 3): ").strip()
        weights.append(float(w))

    # 2. ask user for minimum similarity score filter (0.0 to 1.0)
    min_score = -1.0
    while min_score < 0.0 or min_score > 1.0:
        min_input = input("\nEnter minimum similarity score to show (0.0 to 1.0, e.g. 0.85): ").strip()
        try:
            min_score = float(min_input)
            if min_score < 0.0 or min_score > 1.0:
                print("Please enter a number between 0.0 and 1.0.")
        except ValueError:
            print("Invalid number! Please try again.")
            min_score = -1.0

    # 3. calculate weighted cosine similarity for each classmate in the course
    my_attributes = get_attributes(current_student, feature_columns)
    results = []
    checked_sids = []

    for i in range(0, len(courses)):
        if courses[i]["course_id"] == selected_course and courses[i]["sid"] != sid:
            classmate_sid = courses[i]["sid"]
            if classmate_sid in student_map and classmate_sid not in checked_sids:
                checked_sids.append(classmate_sid)
                classmate = student_map[classmate_sid]
                their_attributes = get_attributes(classmate, feature_columns)
                score = weighted_cosine_similarity(my_attributes, their_attributes, weights)
                score = round(score, 4)

                if score >= min_score:
                    results.append([classmate_sid, classmate["name"], score])

    # 4. sort results from highest score to lowest
    for i in range(0, len(results)):
        for j in range(0, len(results) - i - 1):
            if results[j][2] < results[j + 1][2]:
                temp = results[j]
                results[j] = results[j + 1]
                results[j + 1] = temp

    # 5. print results
    print("\n=== Weighted Similarity Results (" + selected_course + ") ===")
    print("Student: " + sid + " (" + current_student["name"] + ")")

    weight_line = "Weights: "
    for i in range(0, len(feature_columns)):
        weight_line = weight_line + feature_columns[i] + "=" + str(int(weights[i]))
        if i < len(feature_columns) - 1:
            weight_line = weight_line + ", "
    print(weight_line)
    print("Minimum Score Filter: " + str(min_score))
    print("--------------------------------------------------")

    if len(results) == 0:
        print("No classmates met the minimum similarity score.")
    else:
        for i in range(0, len(results)):
            rank = str(i + 1)
            print(rank + ". SID: " + results[i][0] + " | Name: " + results[i][1] + " | Score: " + str(results[i][2]))


# main code
def main():
    if sys.argv[1] == "comparing_input.txt":
        if len(sys.argv) != 3: # check command format
            print("Error: wrong command format")
            print("Use the format: python main.py <comparing_input.txt> <output.csv>")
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

                # ask if user wants weighted similarity comparing with filter for the same course
                use_weighted = input("\nDo you want to do weighted similarity comparing with filter for " + selected_course + "? (y/n): ").strip().lower()
                while use_weighted != "y" and use_weighted != "n":
                    print("Invalid input! Please enter y or n.")
                    use_weighted = input("Do you want to do weighted similarity comparing with filter for " + selected_course + "? (y/n): ").strip().lower()

                if use_weighted == "y":
                    weighted_compare_course(current_student, selected_course, courses, student_map, feature_columns)

                break

            else:
                print("Invalid choice. Please enter 1 or 2.")
    else:
        # start of {input}
        data =[]
        teacher_info = [['Brian_University', 'i am a teacher']]
        if not(filecheck('grouping_input.txt')):
            answer=question_mc(["the expected file called 'grouping_input.txt' is not found"],['(0)create a new one for me so i can keep on using this program','(1)exit'])
            if answer=='0':
                file_rewrite_or_create('grouping_input.txt',str(data))
            else:
                print('Thanks for using')
                quit()
        else:
            data=file_trans_list('grouping_input.txt')

        test_case_data=[                                 #remove the 'test_case_' to use and add it back after using instead of commenting it out
            [[-1,'12345678','Amy'],["ABC123",'1a2b3c'],[1,2,3,4,5]],   #give data more groups to test
            [[0,'14640991','Brian'],["A1B2C3",'11aB'],[5,4,3,2,1]],
            [[1,'27182818','Euler'],["123",'AbC'],[3,3,2,2,1]],
            [[-2,'24681357','Newton'],["F=ma",'apple tree'],[4,1,3,2,1]],
            [[1,'10293847','Toby'],["undertale",'deltarune'],[3,3,2,2,1]],
            [[2,'31415926','Ben'],["123",'AbC'],[3,3,2,2,1]],
            [[0, '33334444', 'Ben'], ["333", '444'], [3, 1, 2, 2, 1]],
            [[1,'10002000','Yu'],["is",'blind'],[3,3,2,2,5]],
            [[1,'41223344','Fox'],["undertale",'deltarune'],[3,3,2,2,4]],
            [[0,'64392211','Luke'],["sky",'walker'],[2,5,1,2,1]],
            [[-3,'48332291','Anakin'],["sky",'guy'],[2,1,2,5,4]],
            [[0,'04932211','Crazy'],["plants",'taco'],[4,1,4,4,1]],
            [[3,'94332291','Dave'],["vs",'zombie'],[2,1,3,2,1]],
            [[3,'94388251','Steve'],["zombii",'nut'],[1,5,5,1,1]],
            [[0,'19975311','Steven'],["uni",'verse'],[1,1,3,2,1]],
            [[-4,'14532291','Ani'],["bky",'tuy'],[5,5,1,2,1]],
            [[0,'45932211','Cran'],["he",'bron'],[4,1,1,5,1]],
            [[3,'44335491','Penny'],["i work at the cheese cake factory",'i wanna be an actress'],[2,1,3,2,1]],
            [[0,'06499211','Steved'],["from",'jcps'],[4,1,5,4,5]],
            [[4,'09992211','Steen'],["bruuh",'damn'],[1,4,3,3,1]],
            [[4,'74532297','Anim'],["before GTA6",'is in the past'],[5,5,1,2,1]],
            [[0,'45932871','Che'],["d",'cheese'],[1,1,1,4,5]],
            [[0,'99335491','u'],["shall",'not pass'],[2,1,3,2,1]],
            [[0,'00399211','k'],["fine",'my bad'],[4,1,6,4,5]],
            [[4,'09992001','San'],["s",'i am from under tale'],[1,4,3,3,1]]
            ]
        test_case_data=[
            [[-1,'12345678','Amy'],["ABC123",'1a2b3c'],[1,2,3,4,5]],
            [[0,'14640991','Brian'],["A1B2C3",'11aB'],[5,4,3,2,1]],
            [[1,'27182818','Euler'],["123",'AbC'],[3,3,2,2,1]],
            [[-2,'24681357','Newton'],["F=ma",'apple tree'],[3,3,2,2,1]],
            [[1,'10293847','Toby'],["undertale",'deltarune'],[3,3,2,2,1]],
            [[2,'31415926','Ben'],["123",'AbC'],[3,3,2,2,1]],
            ]
        #end of {input}

        #start of {process}
        save=False
        limit_for_amount_of_member_per_group=5
        largest_group_index=0
        for i in range(0,len(data)):
            if get_student_group_index_from_data(i)>largest_group_index:
                largest_group_index=get_student_group_index_from_data(i)
        login=False
        save_and_exit=False
        show_starting_menu=True
        to_login_part=False
        to_student_part=False
        to_teacher_part=False
        while save_and_exit==False:
            if show_starting_menu==True:
                quit_or_login=question_mc(['welcome'],['(0)save and exit','(1)login'])   #forgot to restrict input
                if quit_or_login=="0":
                    save_and_exit=True
                if quit_or_login=="1":
                    to_login_part=True
                show_starting_menu=False
            #start of {process->login part}
            if to_login_part==True:
                to_login_part=False
                username = False
                password = False
                identity = ''
                if username == False or password == False:
                    print('----------------------------------------------------------------------------------------------------')
                    un = input('plz insert your username or 8 digit student id:')
                    pw = input('plz insert your password:')
                    user_index = -1
                    i = 0
                    while i < len(teacher_info):
                        if un == teacher_info[i][0]:
                            username = True
                        if pw == teacher_info[i][1]:
                            password = True
                        i = i + 1
                        if username and password:
                            identity = 'teacher'
                    i = 0
                    while i < len(data) and user_index == -1:
                        if un == get_studentid_from_data(i):
                            username = True
                            wrong_username=False
                        else:
                            wrong_username=True
                        if wrong_username==False and pw == get_student_login_password_from_data(i):
                            password = True
                        if username and password:
                            user_index = i
                            if identity == '':
                                identity = 'student'
                        i = i + 1

                if username == False:
                    print('wrong username ')
                if password == False:
                    print('wrong password')
                if username and password:
                    print('login success')
                    login=True
                else:
                    print('login failed')
                    show_starting_menu = True
                    login=False
            #end of {process->login part}
            if login==True:
                login=False
                if identity=='teacher':
                    to_teacher_part=True
                else:
                    to_student_part=True
            #start of {process->student part}
            if to_student_part==True:
                to_student_part=False
                largest_group_index = 0
                for i in range(0, len(data)):
                    if get_student_group_index_from_data(i) > largest_group_index:
                        largest_group_index = get_student_group_index_from_data(i)
                limit_for_amount_of_member_per_group = 5
                show_ungrouped_menu = False
                show_group_leader_menu = False
                show_group_member_menu = False
                to_add_groupmate_part = False
                to_set_preference_part = False
                group_index = get_student_group_index_from_data(user_index)
                if 0 == group_index:
                    show_ungrouped_menu = True
                elif 0 > group_index:
                    show_group_leader_menu = True
                else:
                    show_group_member_menu = True

                if show_ungrouped_menu == True:
                    show_ungrouped_menu = False
                    answer = question_mc(['you are now solo'],['(0)save and exit', '(1)back', '(2)add groupmate', '(3)set preference', '(4)set invite password'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True
                    elif answer == '2':
                        to_add_groupmate_part = True
                        create_new_table = True
                    elif answer == '3':
                        to_set_preference_part = True
                    else:
                        new_invite_password = input('plz enter your new invite password:')
                        data[user_index][1][1] = new_invite_password
                        to_student_part=True

                if show_group_leader_menu == True:
                    print('----------------------------------------------------------------------------------------------------')
                    show_group_leader_menu = False
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    print('group info(', len(student_version_group_info), '/', limit_for_amount_of_member_per_group, ')')
                    for i in range(0, len(student_version_group_info)):
                        print(i + 1, '.', student_version_group_info[i])
                    answer = question_mc(['you are the leader of this group'],
                                        ['(0)save and exit', '(1)back', '(2)add groupmate', '(3)set preference'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True
                    elif answer == '2':
                        to_add_groupmate_part = True
                        create_new_table = False
                    elif answer == '3':
                        to_set_preference_part = True

                if show_group_member_menu == True:
                    print('----------------------------------------------------------------------------------------------------')
                    show_group_member_menu = False
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    print('group info(', len(student_version_group_info), '/', limit_for_amount_of_member_per_group, ')')
                    for i in range(0, len(student_version_group_info)):
                        print(i + 1, '.', student_version_group_info[i])
                    answer = question_mc(['you are a member of this group'], ['(0)save and exit', '(1)back'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True

                #start of {process->student part->add groupmate part}
                if to_add_groupmate_part==True:
                    to_add_groupmate_part=False
                    largest_group_index = 0
                    for i in range(0, len(data)):
                        if get_student_group_index_from_data(i) > largest_group_index:
                            largest_group_index = get_student_group_index_from_data(i)
                    username = False
                    password = False
                    if username == False or password == False:
                        print( '----------------------------------------------------------------------------------------------------')
                        un = input("plz insert that student's 8 digit student id:")
                        pw = input("plz insert that student's invite password:")
                        invited_student_index = -1
                        i = 0
                        while i < len(data) and invited_student_index == -1:
                            if un == get_studentid_from_data(i):
                                username = True
                                right_id=True
                            else:
                                right_id=False
                            if right_id and pw == get_student_invite_password_from_data(i):
                                password = True
                            if username and password :
                                invited_student_index = i
                            i = i + 1

                    if username == False:
                        print('wrong student id ')
                    if password == False:
                        print('wrong password')
                    if get_student_group_index_from_data(invited_student_index) == 0:
                        not_grouped = True
                    elif invited_student_index == -1:
                        print('that student do not exist')
                    else:
                        not_grouped = False
                        print('that student is already in a group')
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    if len(student_version_group_info)<limit_for_amount_of_member_per_group or 0== get_student_group_index_from_data(invited_student_index):
                        have_space=True
                    else:
                        have_space=False
                        print('your group is already full')
                    if username and password and not_grouped and have_space and invited_student_index != -1:
                        if create_new_table == True:
                            largest_group_index = largest_group_index + 1
                            print(largest_group_index, 'p')
                            data[user_index][0][0] = -1 * largest_group_index

                        data[invited_student_index][0][0] = abs(data[user_index][0][0])
                        print('add groupmate success')
                    else:
                        print('add groupmate failed')
                    to_student_part=True
                #end of {process->student part->add groupmate part}

                #start of {process->student part->set preference part}
                if to_set_preference_part==True:
                    to_set_preference_part=False

                    new_preference = []
                    new_preference.append(1 + int(question_mc(['how well can you understand cantonese?'], ['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['how well can you understand english?'],['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['how well can you understand mandarin?'],['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['what is your skill level in this course?'], ['(0)excellent', '(1)good', "(2)not bad", "(3)not so good","(4)bad"])))
                    new_preference.append(1 + int(question_mc(['what is your grade aim for ths project?'],['(0)as high as possible', '(1)high', "(2)high to mid", "(3)mid","(4)lower mid"])))

                    data[user_index][2] = new_preference

                    to_student_part=True
                #end of {process->student part->set preference part}

            #end of {process->student part}

            #start of {process->teacher part}
            if to_teacher_part==True:
                to_teacher_part=False
                to_add_student_part = False
                to_view_student_list_part=False
                to_auto_grouping_part=False
                answer=question_mc(['welcome teacher!'],['(0)save and exit','(1)back','(2)add student to project (u missed some?)','(3)view student list(LOOK AT ALL YOUR BELOVED STUDENTS)','(4)start auto grouping(Warning: remember to save and exit to store it)'])
                if answer == '0':
                    save_and_exit = True
                elif answer == '1':
                    to_login_part = True
                elif answer=='2':
                    to_add_student_part=True
                elif answer=='3':
                    to_view_student_list_part=True
                else:
                    to_auto_grouping_part=True

                #start of {process->teacher part->add student part}
                if to_add_student_part== True:
                    to_add_student_part=False
                    new_student = []
                    id_list = []
                    correct_id = False
                    sure = False
                    _pass = False
                    for i in range(0, len(data)):
                        id_list.append(get_studentid_from_data(i))
                    while sure == False and _pass == False:
                        while correct_id == False and _pass == False:
                            student_id = input("plz insert that student's student id:")
                            if len(student_id) == 8 and student_id not in id_list:
                                correct_id = True
                            elif len(student_id) != 8:
                                print("that student id doesn't exist")
                                ans = question_mc(['do you still want to add student?'], ['(0)yes', '(1)no'])
                                if ans == "1":
                                    _pass = True
                            else:
                                print("that student already exist")
                                ans = question_mc(['do you still want to add student?'], ['(0)yes', '(1)no'])
                                if ans == "1":
                                    _pass = True

                        if sure == False and _pass == False:
                            name = input("plz insert that student's name:")
                            login_password = input("plz insert that student's login password:")
                            correct_id = False
                            print('the student id is :', student_id)
                            print('the name is:', name)
                            print('the login password is:', login_password)
                            answer = question_mc(['are you sure it is correct'], ['(0)yes', '(1)no'])
                            if answer == '0':
                                sure = True
                    if _pass == False:
                        new_student.append([])
                        new_student[0].append(0)
                        new_student[0].append(student_id)
                        new_student[0].append(name)
                        new_student.append([])
                        new_student[1].append(login_password)
                        new_student[1].append(login_password)
                        new_student.append([3, 3, 3, 3, 3])
                        print('student added')
                        data.append(new_student)
                    else:
                        print('student adding process cancelled')

                    to_teacher_part=True
                #end of {process->teacher part->add student part}

                # start of {process->teacher part->view student list part}
                if to_view_student_list_part==True:
                    to_view_student_list_part=False
                    list_to_be_viewed = []
                    for i in range(0, len(data)):
                        info=[]
                        for j in range(0,3):
                            info.append(data[i][0][j])
                        list_to_be_viewed.append(info)
                        list_to_be_viewed[i][0] = len(list_to_be_viewed)
                    print('----------------------------------------------------------------------------------------------------')
                    print('there are ', len(list_to_be_viewed), 'student(s)')
                    print('no | student id | name')
                    for i in range(0, len(list_to_be_viewed)):
                        print(list_to_be_viewed[i])
                    to_teacher_part = True
                # end of {process->teacher part->view student list part}

                #start of {process->teacher part->auto grouping part}
                if to_auto_grouping_part == True:
                    to_auto_grouping_part = False
                    #answer=(['in some cases there will be left over students in situations like','dividing 21 students into groups of 5','loose mode:','advantage:minimize the amount of groups','disadvantage:though our system will try to prevent it but some group may have a lot more group members in some worst cases because i think spliting friends apart is bad','strict mode:','advantage:amount of members in a group will not exceed the limit','disadvantage:there may be a lot of groups with small amount of members same reason for disadvantage of loose mode','','plz pick a mode'],['(0)back','(1)loose mode','(2)strict mode'])
                    #if answer=='0':
                        #to_teacher_part=True   #scraped due to time
                    #elif answer=='1':
                        #mode='loose mode'
                    #else:
                        #mode='strict mode'
                    # start of initializing groups and ungrouped
                    groups = ['groups:']
                    ungrouped = []
                    for i in range(1, largest_group_index + 1):
                        empty_group = [[i, [0, 0, 0, 0, 0]]]
                        groups.append(empty_group)
                    for j in range(0, len(data)):
                        the_group_index = get_student_group_index_from_data(j)
                        if the_group_index == 0:
                            that_student = [0]
                            for k in range(1, 3):
                                that_student.append(data[j][0][k])
                            that_student.append(get_student_preference_from_data(j))
                            ungrouped.append(that_student)
                        else:
                            groups[abs(the_group_index)].append(data[j][0])
                            if the_group_index < 0:
                                groups[abs(the_group_index)][0][1] = get_student_preference_from_data(j)
                    # end of initializing groups and ungrouped

                    # start of initializing grouping field
                    grouping_field = [[], []]
                    for i in range(1, len(groups)):
                        space_value_of_this_group = limit_for_amount_of_member_per_group + 1 - len(groups[i])
                        if space_value_of_this_group > 0:
                            offer_amount = [0]
                            offer_amount.append(space_value_of_this_group)
                            that_group = groups[i][0]  # need to change preference to rank
                            that_group.append(offer_amount)
                            grouping_field[0].append(that_group)
                    for i in range(0, len(ungrouped)):
                        that_student = []
                        that_student.append(ungrouped[i][1])
                        that_student.append(ungrouped[i][3])  # need to change preference to rank
                        that_student.append([])
                        grouping_field[1].append(that_student)

                    groups_ranks = []
                    for g in range(0, len(grouping_field[0])):  # turns prefernce to rank
                        studentid_similarity_score = []
                        for s in range(0, len(grouping_field[1])):
                            this_student_similarity_info = []
                            this_student_similarity_info.append(grouping_field[1][s][0])  # add student id
                            this_student_similarity_info.append(cosine_similarity_function(grouping_field[1][s][1], grouping_field[0][g][1]))  # add similarity score
                            studentid_similarity_score.append(this_student_similarity_info)

                        for i in range(0, len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                            for j in range(0, len(studentid_similarity_score) - i - 1):
                                if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                    studentid_similarity_score[j], studentid_similarity_score[j + 1] = studentid_similarity_score[j + 1], studentid_similarity_score[j]
                        this_group_rank = []
                        for i in range(0, len(studentid_similarity_score)):
                            this_group_rank.append(studentid_similarity_score[i][0])
                        groups_ranks.append(this_group_rank)
                    # for i in range(0,len(groups_ranks)):
                    #   print('gr',i,groups_ranks[i])
                    students_ranks = []
                    for s in range(0, len(grouping_field[1])):  # turn preference to rank but for student
                        studentid_similarity_score = []
                        for g in range(0, len(grouping_field[0])):
                            this_student_similarity_info = []
                            this_student_similarity_info.append(grouping_field[0][g][0])  # add group id
                            this_student_similarity_info.append(cosine_similarity_function(grouping_field[0][g][1],grouping_field[1][s][1]))  # add similarity score
                            studentid_similarity_score.append(this_student_similarity_info)
                            # print('student',s,'this group similarity info',this_student_similarity_info)
                        for i in range(0, len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                            for j in range(0, len(studentid_similarity_score) - i - 1):
                                if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                    studentid_similarity_score[j], studentid_similarity_score[j + 1] = studentid_similarity_score[j + 1], studentid_similarity_score[j]
                        this_student_rank = []
                        for i in range(0, len(studentid_similarity_score)):
                            this_student_rank.append(studentid_similarity_score[i][0])
                        students_ranks.append(this_student_rank)
                        # print('students ranks',i,students_ranks)
                    # for i in range(0,len(students_ranks)):
                    #    print('sr',i,students_ranks[i])
                    for i in range(0, len(grouping_field[0])):
                        grouping_field[0][i][1] = groups_ranks[i]
                    for i in range(0, len(grouping_field[1])):
                        grouping_field[1][i][1] = students_ranks[i]
                    # end of initializing grouping field
                    loop = 0
                    student_to_be_added_to_group = []
                    while len(grouping_field[1]) > 0:  # if have ungrouped
                        #   print('start of loop:',loop)
                        # for i in range(0, 2):
                        # print('i value is', i)
                        #      print('________________________________')
                        #      for j in range(0, len(grouping_field[i])):
                        #         print(grouping_field[i][j])
                        #   print('----------------------')
                        if len(grouping_field[0]) > 0:
                            # start of gale shapley algorithm
                            # step1

                            #    print('loop',loop,'step1:')
                            #     for i in range(0, 2):
                            #         print('i value is', i)
                            #         print('________________________________')
                            #          for j in range(0, len(grouping_field[i])):
                            #               print(grouping_field[i][j])
                            for g in range(0, len(grouping_field[0])):  # offer ungrouped and remove those ungrouped from that group's rank list
                                this_group_id = grouping_field[0][g][0]
                                offer_quota = grouping_field[0][g][2][1] - grouping_field[0][g][2][0]
                                if offer_quota>len(grouping_field[1]):
                                    offer_quota=len(grouping_field[1])
                                offer_to_be_made = []
                                for i in range(0, offer_quota):
                                    offer_to_be_made.append(grouping_field[0][g][1].pop(0))
                                for i in range(0, len(offer_to_be_made)):  # send offer
                                    for j in range(0, len(grouping_field[1])):
                                        if grouping_field[1][j][0] == offer_to_be_made[i]:
                                            grouping_field[1][j][2].append(grouping_field[0][g][0])  # add offer to offer room
                            # step2
                            #       print('loop', loop, 'step2:')
                            #       for i in range(0, 2):
                            #         print('i value is', i)
                            #         print('________________________________')
                            #         for j in range(0, len(grouping_field[i])):
                            #              print(grouping_field[i][j])
                            rejected_groups = []
                            for i in range(0, len(grouping_field[1])):  # student reject offer
                                while len(grouping_field[1][i][2]) > 1:  # dediceds which offer to reject
                                    if grouping_field[1][i][1].index(grouping_field[1][i][2][0]) > grouping_field[1][i][1].index(grouping_field[1][i][2][1]):
                                        rejected_groups.append(grouping_field[1][i][2].pop(0))
                                    else:
                                        rejected_groups.append(grouping_field[1][i][2].pop(1))
                            for i in range(0, len(grouping_field[0])):  # refresh offer quota for each group
                                rejection_received = 0
                                for j in range(0, len(rejected_groups)):
                                    if rejected_groups[j] == grouping_field[0][i][0]:
                                        rejection_received = rejection_received + 1
                                grouping_field[0][i][2][0] = grouping_field[0][i][2][1] - rejection_received
                            # step3

                            #     print('loop', loop, 'step3:')
                            #     for i in range(0, 2):
                            #        print('i value is', i)
                            #          print('________________________________')
                            #         for j in range(0, len(grouping_field[i])):
                            #               print(grouping_field[i][j])
                            full_groups = []
                            for i in range(0, len(grouping_field[0])):  # remove full gorups
                                #           print('before step3,i:',i)
                                #            print(grouping_field[0][i])
                                if grouping_field[0][i][2][0] == grouping_field[0][i][2][1] or len(grouping_field[0][i][1]) == 0:
                                    full_groups.append(i)
                            for i in range(0, len(full_groups)):  # not work cuz list shranked
                                index = full_groups[i] - i
                                grouping_field[0].pop(index)

                            accepted_students = []
                            for i in range(0, len(grouping_field[1])):  # remove students who accepted offer
                                if len(grouping_field[1][i][2]) > 0:
                                    accepted_student_info = []
                                    accepted_student_info.append(grouping_field[1][i][0])
                                    accepted_student_info.append(grouping_field[1][i][2][0])
                                    student_to_be_added_to_group.append(accepted_student_info)
                                    accepted_students.append(i)
                            for i in range(0, len(accepted_students)):
                                grouping_field[1].pop(accepted_students[i] - i)

                        else:
                            # create new group by picking an ungrouped as new group leader
                            largest_group_index = largest_group_index + 1
                            new_leader_info = grouping_field[1].pop(0)
                            add_to_group_info = []
                            add_to_group_info.append(new_leader_info[0])
                            add_to_group_info.append(-1 * largest_group_index)
                            student_to_be_added_to_group.append(add_to_group_info)
                            new_group_info = [largest_group_index]
                            studentid_similarity_score = []
                            for s in range(0, len(grouping_field[1])):
                                this_student_similarity_info = []
                                this_student_similarity_info.append(grouping_field[1][s][0])  # add student id
                                this_student_similarity_info.append(cosine_similarity_function(grouping_field[1][s][1],new_leader_info[1]))  # add similarity score
                                studentid_similarity_score.append(this_student_similarity_info)

                            for i in range(0,len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                                for j in range(0, len(studentid_similarity_score) - i - 1):
                                    if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                        studentid_similarity_score[j], studentid_similarity_score[j + 1] = \
                                        studentid_similarity_score[j + 1], studentid_similarity_score[j]

                            this_group_rank = []
                            for i in range(0,len(studentid_similarity_score)):  # adds each group's rank into the grouping field
                                this_group_rank.append(studentid_similarity_score[i][0])
                            groups_ranks.append(this_group_rank)
                            new_group_info.append(this_group_rank)
                            new_group_info.append([0, 4])
                            grouping_field[0].append(new_group_info)
                            for i in range(0, len(grouping_field[1])):
                                grouping_field[1][i][1] = [largest_group_index]
                    # loop=loop+1
                    #  print('-------------------------------------------------')
                    # for i in range(1,len(groups)):
                    # print('________________________________')
                    # for j in range(0,len(groups[i])):
                    #     print(groups[i][j])
                    # print('________________________________')
                    # for i in range(0,len(ungrouped)):
                    # print(ungrouped[i])
                    # print('________________________________')
                    # for i in range(0,2):
                    #    print('i value is',i)
                    # print('________________________________')
                    #   for j in range(0,len(grouping_field[i])):
                    #     print(grouping_field[i][j])
                    # for i in range(0,2):
                    #    print('i value is',i)
                    #    print('________________________________')
                    #    for j in range(0,len(grouping_field[i])):
                    #        print(grouping_field[i][j])
                    # for i in range(0,len(student_to_be_added_to_group)):
                    #    print(student_to_be_added_to_group[i])
                    for i in range(0, len(student_to_be_added_to_group)):
                        for j in range(0, len(data)):
                            if get_studentid_from_data(j) == student_to_be_added_to_group[i][0]:
                                data[j][0][0] = student_to_be_added_to_group[i][1]
                    # for i in range(0,len(data)):
                    #    print(data[i])
                    groups = [['groups:']]
                    for i in range(1, largest_group_index + 1):
                        empty_group = ['group ' + str(i)]
                        groups.append(empty_group)
                    for i in range(0, len(data)):
                        the_group_index = get_student_group_index_from_data(i)
                        groups[abs(the_group_index)].append(data[i][0])
                    print('-----------------------------------------------------------------------------------------------------------------------------')
                    print('groups:')
                    for i in range(1, len(groups)):
                        print('____________________________________________________________________________________________________')
                        for j in range(0, len(groups[i])):
                            print(groups[i][j])

                    answer=question_mc(['do you wanna save it into a file or just save it?'],['(0)save it into file','(1)no ,just save it! no need to put it into output.txt'])
                    if answer=='0':
                        save=True
                        file_to_be_saved=groups
                    to_teacher_part = True
                #end of {process->teacher part->auto grouping part}



                #end of {process->teacher part}


            #end of {process}

        #start of {output}
        file_rewrite_or_create('grouping_input.txt',str(data))
        if save==True:
            file_rewrite_or_create('grouping_output.txt',str(groups))
        print('----------------------------------------------------------------------------------------------------')
        print('thanks for using')
        #end of {output}
        #functions

        # start of {input}
        data =[]
        teacher_info = [['Brian_University', 'i am a teacher']]
        if not(filecheck('grouping_input.txt')):
            answer=question_mc(["the expected file called 'grouping_input.txt' is not found"],['(0)create a new one for me so i can keep on using this program','(1)exit'])
            if answer=='0':
                file_rewrite_or_create('grouping_input.txt',str(data))
            else:
                print('Thanks for using')
                quit()
        else:
            data=file_trans_list('grouping_input.txt')

        test_case_data=[                                 #remove the 'test_case_' to use and add it back after using instead of commenting it out
            [[-1,'12345678','Amy'],["ABC123",'1a2b3c'],[1,2,3,4,5]],   #give data more groups to test
            [[0,'14640991','Brian'],["A1B2C3",'11aB'],[5,4,3,2,1]],
            [[1,'27182818','Euler'],["123",'AbC'],[3,3,2,2,1]],
            [[-2,'24681357','Newton'],["F=ma",'apple tree'],[4,1,3,2,1]],
            [[1,'10293847','Toby'],["undertale",'deltarune'],[3,3,2,2,1]],
            [[2,'31415926','Ben'],["123",'AbC'],[3,3,2,2,1]],
            [[0, '33334444', 'Ben'], ["333", '444'], [3, 1, 2, 2, 1]],
            [[1,'10002000','Yu'],["is",'blind'],[3,3,2,2,5]],
            [[1,'41223344','Fox'],["undertale",'deltarune'],[3,3,2,2,4]],
            [[0,'64392211','Luke'],["sky",'walker'],[2,5,1,2,1]],
            [[-3,'48332291','Anakin'],["sky",'guy'],[2,1,2,5,4]],
            [[0,'04932211','Crazy'],["plants",'taco'],[4,1,4,4,1]],
            [[3,'94332291','Dave'],["vs",'zombie'],[2,1,3,2,1]],
            [[3,'94388251','Steve'],["zombii",'nut'],[1,5,5,1,1]],
            [[0,'19975311','Steven'],["uni",'verse'],[1,1,3,2,1]],
            [[-4,'14532291','Ani'],["bky",'tuy'],[5,5,1,2,1]],
            [[0,'45932211','Cran'],["he",'bron'],[4,1,1,5,1]],
            [[3,'44335491','Penny'],["i work at the cheese cake factory",'i wanna be an actress'],[2,1,3,2,1]],
            [[0,'06499211','Steved'],["from",'jcps'],[4,1,5,4,5]],
            [[4,'09992211','Steen'],["bruuh",'damn'],[1,4,3,3,1]],
            [[4,'74532297','Anim'],["before GTA6",'is in the past'],[5,5,1,2,1]],
            [[0,'45932871','Che'],["d",'cheese'],[1,1,1,4,5]],
            [[0,'99335491','u'],["shall",'not pass'],[2,1,3,2,1]],
            [[0,'00399211','k'],["fine",'my bad'],[4,1,6,4,5]],
            [[4,'09992001','San'],["s",'i am from under tale'],[1,4,3,3,1]]
            ]
        test_case_data=[
            [[-1,'12345678','Amy'],["ABC123",'1a2b3c'],[1,2,3,4,5]],
            [[0,'14640991','Brian'],["A1B2C3",'11aB'],[5,4,3,2,1]],
            [[1,'27182818','Euler'],["123",'AbC'],[3,3,2,2,1]],
            [[-2,'24681357','Newton'],["F=ma",'apple tree'],[3,3,2,2,1]],
            [[1,'10293847','Toby'],["undertale",'deltarune'],[3,3,2,2,1]],
            [[2,'31415926','Ben'],["123",'AbC'],[3,3,2,2,1]],
            ]
        #end of {input}

        #start of {process}
        save=False
        limit_for_amount_of_member_per_group=5
        largest_group_index=0
        for i in range(0,len(data)):
            if get_student_group_index_from_data(i)>largest_group_index:
                largest_group_index=get_student_group_index_from_data(i)
        login=False
        save_and_exit=False
        show_starting_menu=True
        to_login_part=False
        to_student_part=False
        to_teacher_part=False
        while save_and_exit==False:
            if show_starting_menu==True:
                quit_or_login=question_mc(['welcome'],['(0)save and exit','(1)login'])   #forgot to restrict input
                if quit_or_login=="0":
                    save_and_exit=True
                if quit_or_login=="1":
                    to_login_part=True
                show_starting_menu=False
            #start of {process->login part}
            if to_login_part==True:
                to_login_part=False
                username = False
                password = False
                identity = ''
                if username == False or password == False:
                    print('----------------------------------------------------------------------------------------------------')
                    un = input('plz insert your username or 8 digit student id:')
                    pw = input('plz insert your password:')
                    user_index = -1
                    i = 0
                    while i < len(teacher_info):
                        if un == teacher_info[i][0]:
                            username = True
                        if pw == teacher_info[i][1]:
                            password = True
                        i = i + 1
                        if username and password:
                            identity = 'teacher'
                    i = 0
                    while i < len(data) and user_index == -1:
                        if un == get_studentid_from_data(i):
                            username = True
                            wrong_username=False
                        else:
                            wrong_username=True
                        if wrong_username==False and pw == get_student_login_password_from_data(i):
                            password = True
                        if username and password:
                            user_index = i
                            if identity == '':
                                identity = 'student'
                        i = i + 1

                if username == False:
                    print('wrong username ')
                if password == False:
                    print('wrong password')
                if username and password:
                    print('login success')
                    login=True
                else:
                    print('login failed')
                    show_starting_menu = True
                    login=False
            #end of {process->login part}
            if login==True:
                login=False
                if identity=='teacher':
                    to_teacher_part=True
                else:
                    to_student_part=True
            #start of {process->student part}
            if to_student_part==True:
                to_student_part=False
                largest_group_index = 0
                for i in range(0, len(data)):
                    if get_student_group_index_from_data(i) > largest_group_index:
                        largest_group_index = get_student_group_index_from_data(i)
                limit_for_amount_of_member_per_group = 5
                show_ungrouped_menu = False
                show_group_leader_menu = False
                show_group_member_menu = False
                to_add_groupmate_part = False
                to_set_preference_part = False
                group_index = get_student_group_index_from_data(user_index)
                if 0 == group_index:
                    show_ungrouped_menu = True
                elif 0 > group_index:
                    show_group_leader_menu = True
                else:
                    show_group_member_menu = True

                if show_ungrouped_menu == True:
                    show_ungrouped_menu = False
                    answer = question_mc(['you are now solo'],['(0)save and exit', '(1)back', '(2)add groupmate', '(3)set preference', '(4)set invite password'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True
                    elif answer == '2':
                        to_add_groupmate_part = True
                        create_new_table = True
                    elif answer == '3':
                        to_set_preference_part = True
                    else:
                        new_invite_password = input('plz enter your new invite password:')
                        data[user_index][1][1] = new_invite_password
                        to_student_part=True

                if show_group_leader_menu == True:
                    print('----------------------------------------------------------------------------------------------------')
                    show_group_leader_menu = False
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    print('group info(', len(student_version_group_info), '/', limit_for_amount_of_member_per_group, ')')
                    for i in range(0, len(student_version_group_info)):
                        print(i + 1, '.', student_version_group_info[i])
                    answer = question_mc(['you are the leader of this group'],
                                        ['(0)save and exit', '(1)back', '(2)add groupmate', '(3)set preference'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True
                    elif answer == '2':
                        to_add_groupmate_part = True
                        create_new_table = False
                    elif answer == '3':
                        to_set_preference_part = True

                if show_group_member_menu == True:
                    print('----------------------------------------------------------------------------------------------------')
                    show_group_member_menu = False
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    print('group info(', len(student_version_group_info), '/', limit_for_amount_of_member_per_group, ')')
                    for i in range(0, len(student_version_group_info)):
                        print(i + 1, '.', student_version_group_info[i])
                    answer = question_mc(['you are a member of this group'], ['(0)save and exit', '(1)back'])
                    if answer == '0':
                        save_and_exit = True
                    elif answer == '1':
                        to_login_part = True

                #start of {process->student part->add groupmate part}
                if to_add_groupmate_part==True:
                    to_add_groupmate_part=False
                    largest_group_index = 0
                    for i in range(0, len(data)):
                        if get_student_group_index_from_data(i) > largest_group_index:
                            largest_group_index = get_student_group_index_from_data(i)
                    username = False
                    password = False
                    if username == False or password == False:
                        print( '----------------------------------------------------------------------------------------------------')
                        un = input("plz insert that student's 8 digit student id:")
                        pw = input("plz insert that student's invite password:")
                        invited_student_index = -1
                        i = 0
                        while i < len(data) and invited_student_index == -1:
                            if un == get_studentid_from_data(i):
                                username = True
                                right_id=True
                            else:
                                right_id=False
                            if right_id and pw == get_student_invite_password_from_data(i):
                                password = True
                            if username and password :
                                invited_student_index = i
                            i = i + 1

                    if username == False:
                        print('wrong student id ')
                    if password == False:
                        print('wrong password')
                    if get_student_group_index_from_data(invited_student_index) == 0:
                        not_grouped = True
                    elif invited_student_index == -1:
                        print('that student do not exist')
                    else:
                        not_grouped = False
                        print('that student is already in a group')
                    student_version_group_info = []
                    for i in range(0, len(data)):
                        if abs(group_index) == abs(get_student_group_index_from_data(i)):
                            student_version_group_info.append(get_student_name_from_data(i))
                    if len(student_version_group_info)<limit_for_amount_of_member_per_group or 0== get_student_group_index_from_data(invited_student_index):
                        have_space=True
                    else:
                        have_space=False
                        print('your group is already full')
                    if username and password and not_grouped and have_space and invited_student_index != -1:
                        if create_new_table == True:
                            largest_group_index = largest_group_index + 1
                            print(largest_group_index, 'p')
                            data[user_index][0][0] = -1 * largest_group_index

                        data[invited_student_index][0][0] = abs(data[user_index][0][0])
                        print('add groupmate success')
                    else:
                        print('add groupmate failed')
                    to_student_part=True
                #end of {process->student part->add groupmate part}

                #start of {process->student part->set preference part}
                if to_set_preference_part==True:
                    to_set_preference_part=False

                    new_preference = []
                    new_preference.append(1 + int(question_mc(['how well can you understand cantonese?'], ['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['how well can you understand english?'],['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['how well can you understand mandarin?'],['(0)excellent', '(1)good', "(2)kinda", "(3)not so good","(4)i can't"])))
                    new_preference.append(1 + int(question_mc(['what is your skill level in this course?'], ['(0)excellent', '(1)good', "(2)not bad", "(3)not so good","(4)bad"])))
                    new_preference.append(1 + int(question_mc(['what is your grade aim for ths project?'],['(0)as high as possible', '(1)high', "(2)high to mid", "(3)mid","(4)lower mid"])))

                    data[user_index][2] = new_preference

                    to_student_part=True
                #end of {process->student part->set preference part}

            #end of {process->student part}

            #start of {process->teacher part}
            if to_teacher_part==True:
                to_teacher_part=False
                to_add_student_part = False
                to_view_student_list_part=False
                to_auto_grouping_part=False
                answer=question_mc(['welcome teacher!'],['(0)save and exit','(1)back','(2)add student to project (u missed some?)','(3)view student list(LOOK AT ALL YOUR BELOVED STUDENTS)','(4)start auto grouping(Warning: remember to save and exit to store it)'])
                if answer == '0':
                    save_and_exit = True
                elif answer == '1':
                    to_login_part = True
                elif answer=='2':
                    to_add_student_part=True
                elif answer=='3':
                    to_view_student_list_part=True
                else:
                    to_auto_grouping_part=True

                #start of {process->teacher part->add student part}
                if to_add_student_part== True:
                    to_add_student_part=False
                    new_student = []
                    id_list = []
                    correct_id = False
                    sure = False
                    _pass = False
                    for i in range(0, len(data)):
                        id_list.append(get_studentid_from_data(i))
                    while sure == False and _pass == False:
                        while correct_id == False and _pass == False:
                            student_id = input("plz insert that student's student id:")
                            if len(student_id) == 8 and student_id not in id_list:
                                correct_id = True
                            elif len(student_id) != 8:
                                print("that student id doesn't exist")
                                ans = question_mc(['do you still want to add student?'], ['(0)yes', '(1)no'])
                                if ans == "1":
                                    _pass = True
                            else:
                                print("that student already exist")
                                ans = question_mc(['do you still want to add student?'], ['(0)yes', '(1)no'])
                                if ans == "1":
                                    _pass = True

                        if sure == False and _pass == False:
                            name = input("plz insert that student's name:")
                            login_password = input("plz insert that student's login password:")
                            correct_id = False
                            print('the student id is :', student_id)
                            print('the name is:', name)
                            print('the login password is:', login_password)
                            answer = question_mc(['are you sure it is correct'], ['(0)yes', '(1)no'])
                            if answer == '0':
                                sure = True
                    if _pass == False:
                        new_student.append([])
                        new_student[0].append(0)
                        new_student[0].append(student_id)
                        new_student[0].append(name)
                        new_student.append([])
                        new_student[1].append(login_password)
                        new_student[1].append(login_password)
                        new_student.append([3, 3, 3, 3, 3])
                        print('student added')
                        data.append(new_student)
                    else:
                        print('student adding process cancelled')

                    to_teacher_part=True
                #end of {process->teacher part->add student part}

                # start of {process->teacher part->view student list part}
                if to_view_student_list_part==True:
                    to_view_student_list_part=False
                    list_to_be_viewed = []
                    for i in range(0, len(data)):
                        info=[]
                        for j in range(0,3):
                            info.append(data[i][0][j])
                        list_to_be_viewed.append(info)
                        list_to_be_viewed[i][0] = len(list_to_be_viewed)
                    print('----------------------------------------------------------------------------------------------------')
                    print('there are ', len(list_to_be_viewed), 'student(s)')
                    print('no | student id | name')
                    for i in range(0, len(list_to_be_viewed)):
                        print(list_to_be_viewed[i])
                    to_teacher_part = True
                # end of {process->teacher part->view student list part}

                #start of {process->teacher part->auto grouping part}
                if to_auto_grouping_part == True:
                    to_auto_grouping_part = False
                    #answer=(['in some cases there will be left over students in situations like','dividing 21 students into groups of 5','loose mode:','advantage:minimize the amount of groups','disadvantage:though our system will try to prevent it but some group may have a lot more group members in some worst cases because i think spliting friends apart is bad','strict mode:','advantage:amount of members in a group will not exceed the limit','disadvantage:there may be a lot of groups with small amount of members same reason for disadvantage of loose mode','','plz pick a mode'],['(0)back','(1)loose mode','(2)strict mode'])
                    #if answer=='0':
                        #to_teacher_part=True   #scraped due to time
                    #elif answer=='1':
                        #mode='loose mode'
                    #else:
                        #mode='strict mode'
                    # start of initializing groups and ungrouped
                    groups = ['groups:']
                    ungrouped = []
                    for i in range(1, largest_group_index + 1):
                        empty_group = [[i, [0, 0, 0, 0, 0]]]
                        groups.append(empty_group)
                    for j in range(0, len(data)):
                        the_group_index = get_student_group_index_from_data(j)
                        if the_group_index == 0:
                            that_student = [0]
                            for k in range(1, 3):
                                that_student.append(data[j][0][k])
                            that_student.append(get_student_preference_from_data(j))
                            ungrouped.append(that_student)
                        else:
                            groups[abs(the_group_index)].append(data[j][0])
                            if the_group_index < 0:
                                groups[abs(the_group_index)][0][1] = get_student_preference_from_data(j)
                    # end of initializing groups and ungrouped

                    # start of initializing grouping field
                    grouping_field = [[], []]
                    for i in range(1, len(groups)):
                        space_value_of_this_group = limit_for_amount_of_member_per_group + 1 - len(groups[i])
                        if space_value_of_this_group > 0:
                            offer_amount = [0]
                            offer_amount.append(space_value_of_this_group)
                            that_group = groups[i][0]  # need to change preference to rank
                            that_group.append(offer_amount)
                            grouping_field[0].append(that_group)
                    for i in range(0, len(ungrouped)):
                        that_student = []
                        that_student.append(ungrouped[i][1])
                        that_student.append(ungrouped[i][3])  # need to change preference to rank
                        that_student.append([])
                        grouping_field[1].append(that_student)

                    groups_ranks = []
                    for g in range(0, len(grouping_field[0])):  # turns prefernce to rank
                        studentid_similarity_score = []
                        for s in range(0, len(grouping_field[1])):
                            this_student_similarity_info = []
                            this_student_similarity_info.append(grouping_field[1][s][0])  # add student id
                            this_student_similarity_info.append(cosine_similarity_function(grouping_field[1][s][1], grouping_field[0][g][1]))  # add similarity score
                            studentid_similarity_score.append(this_student_similarity_info)

                        for i in range(0, len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                            for j in range(0, len(studentid_similarity_score) - i - 1):
                                if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                    studentid_similarity_score[j], studentid_similarity_score[j + 1] = studentid_similarity_score[j + 1], studentid_similarity_score[j]
                        this_group_rank = []
                        for i in range(0, len(studentid_similarity_score)):
                            this_group_rank.append(studentid_similarity_score[i][0])
                        groups_ranks.append(this_group_rank)
                    # for i in range(0,len(groups_ranks)):
                    #   print('gr',i,groups_ranks[i])
                    students_ranks = []
                    for s in range(0, len(grouping_field[1])):  # turn preference to rank but for student
                        studentid_similarity_score = []
                        for g in range(0, len(grouping_field[0])):
                            this_student_similarity_info = []
                            this_student_similarity_info.append(grouping_field[0][g][0])  # add group id
                            this_student_similarity_info.append(cosine_similarity_function(grouping_field[0][g][1],grouping_field[1][s][1]))  # add similarity score
                            studentid_similarity_score.append(this_student_similarity_info)
                            # print('student',s,'this group similarity info',this_student_similarity_info)
                        for i in range(0, len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                            for j in range(0, len(studentid_similarity_score) - i - 1):
                                if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                    studentid_similarity_score[j], studentid_similarity_score[j + 1] = studentid_similarity_score[j + 1], studentid_similarity_score[j]
                        this_student_rank = []
                        for i in range(0, len(studentid_similarity_score)):
                            this_student_rank.append(studentid_similarity_score[i][0])
                        students_ranks.append(this_student_rank)
                        # print('students ranks',i,students_ranks)
                    # for i in range(0,len(students_ranks)):
                    #    print('sr',i,students_ranks[i])
                    for i in range(0, len(grouping_field[0])):
                        grouping_field[0][i][1] = groups_ranks[i]
                    for i in range(0, len(grouping_field[1])):
                        grouping_field[1][i][1] = students_ranks[i]
                    # end of initializing grouping field
                    loop = 0
                    student_to_be_added_to_group = []
                    while len(grouping_field[1]) > 0:  # if have ungrouped
                        #   print('start of loop:',loop)
                        # for i in range(0, 2):
                        # print('i value is', i)
                        #      print('________________________________')
                        #      for j in range(0, len(grouping_field[i])):
                        #         print(grouping_field[i][j])
                        #   print('----------------------')
                        if len(grouping_field[0]) > 0:
                            # start of gale shapley algorithm
                            # step1

                            #    print('loop',loop,'step1:')
                            #     for i in range(0, 2):
                            #         print('i value is', i)
                            #         print('________________________________')
                            #          for j in range(0, len(grouping_field[i])):
                            #               print(grouping_field[i][j])
                            for g in range(0, len(grouping_field[0])):  # offer ungrouped and remove those ungrouped from that group's rank list
                                this_group_id = grouping_field[0][g][0]
                                offer_quota = grouping_field[0][g][2][1] - grouping_field[0][g][2][0]
                                if offer_quota>len(grouping_field[1]):
                                    offer_quota=len(grouping_field[1])
                                offer_to_be_made = []
                                for i in range(0, offer_quota):
                                    offer_to_be_made.append(grouping_field[0][g][1].pop(0))
                                for i in range(0, len(offer_to_be_made)):  # send offer
                                    for j in range(0, len(grouping_field[1])):
                                        if grouping_field[1][j][0] == offer_to_be_made[i]:
                                            grouping_field[1][j][2].append(grouping_field[0][g][0])  # add offer to offer room
                            # step2
                            #       print('loop', loop, 'step2:')
                            #       for i in range(0, 2):
                            #         print('i value is', i)
                            #         print('________________________________')
                            #         for j in range(0, len(grouping_field[i])):
                            #              print(grouping_field[i][j])
                            rejected_groups = []
                            for i in range(0, len(grouping_field[1])):  # student reject offer
                                while len(grouping_field[1][i][2]) > 1:  # dediceds which offer to reject
                                    if grouping_field[1][i][1].index(grouping_field[1][i][2][0]) > grouping_field[1][i][1].index(grouping_field[1][i][2][1]):
                                        rejected_groups.append(grouping_field[1][i][2].pop(0))
                                    else:
                                        rejected_groups.append(grouping_field[1][i][2].pop(1))
                            for i in range(0, len(grouping_field[0])):  # refresh offer quota for each group
                                rejection_received = 0
                                for j in range(0, len(rejected_groups)):
                                    if rejected_groups[j] == grouping_field[0][i][0]:
                                        rejection_received = rejection_received + 1
                                grouping_field[0][i][2][0] = grouping_field[0][i][2][1] - rejection_received
                            # step3

                            #     print('loop', loop, 'step3:')
                            #     for i in range(0, 2):
                            #        print('i value is', i)
                            #          print('________________________________')
                            #         for j in range(0, len(grouping_field[i])):
                            #               print(grouping_field[i][j])
                            full_groups = []
                            for i in range(0, len(grouping_field[0])):  # remove full gorups
                                #           print('before step3,i:',i)
                                #            print(grouping_field[0][i])
                                if grouping_field[0][i][2][0] == grouping_field[0][i][2][1] or len(grouping_field[0][i][1]) == 0:
                                    full_groups.append(i)
                            for i in range(0, len(full_groups)):  # not work cuz list shranked
                                index = full_groups[i] - i
                                grouping_field[0].pop(index)

                            accepted_students = []
                            for i in range(0, len(grouping_field[1])):  # remove students who accepted offer
                                if len(grouping_field[1][i][2]) > 0:
                                    accepted_student_info = []
                                    accepted_student_info.append(grouping_field[1][i][0])
                                    accepted_student_info.append(grouping_field[1][i][2][0])
                                    student_to_be_added_to_group.append(accepted_student_info)
                                    accepted_students.append(i)
                            for i in range(0, len(accepted_students)):
                                grouping_field[1].pop(accepted_students[i] - i)

                        else:
                            # create new group by picking an ungrouped as new group leader
                            largest_group_index = largest_group_index + 1
                            new_leader_info = grouping_field[1].pop(0)
                            add_to_group_info = []
                            add_to_group_info.append(new_leader_info[0])
                            add_to_group_info.append(-1 * largest_group_index)
                            student_to_be_added_to_group.append(add_to_group_info)
                            new_group_info = [largest_group_index]
                            studentid_similarity_score = []
                            for s in range(0, len(grouping_field[1])):
                                this_student_similarity_info = []
                                this_student_similarity_info.append(grouping_field[1][s][0])  # add student id
                                this_student_similarity_info.append(cosine_similarity_function(grouping_field[1][s][1],new_leader_info[1]))  # add similarity score
                                studentid_similarity_score.append(this_student_similarity_info)

                            for i in range(0,len(studentid_similarity_score)):  # sort studentid_similarity_score to represent rank
                                for j in range(0, len(studentid_similarity_score) - i - 1):
                                    if studentid_similarity_score[j][1] < studentid_similarity_score[j + 1][1]:
                                        studentid_similarity_score[j], studentid_similarity_score[j + 1] = \
                                        studentid_similarity_score[j + 1], studentid_similarity_score[j]

                            this_group_rank = []
                            for i in range(0,len(studentid_similarity_score)):  # adds each group's rank into the grouping field
                                this_group_rank.append(studentid_similarity_score[i][0])
                            groups_ranks.append(this_group_rank)
                            new_group_info.append(this_group_rank)
                            new_group_info.append([0, 4])
                            grouping_field[0].append(new_group_info)
                            for i in range(0, len(grouping_field[1])):
                                grouping_field[1][i][1] = [largest_group_index]
                    # loop=loop+1
                    #  print('-------------------------------------------------')
                    # for i in range(1,len(groups)):
                    # print('________________________________')
                    # for j in range(0,len(groups[i])):
                    #     print(groups[i][j])
                    # print('________________________________')
                    # for i in range(0,len(ungrouped)):
                    # print(ungrouped[i])
                    # print('________________________________')
                    # for i in range(0,2):
                    #    print('i value is',i)
                    # print('________________________________')
                    #   for j in range(0,len(grouping_field[i])):
                    #     print(grouping_field[i][j])
                    # for i in range(0,2):
                    #    print('i value is',i)
                    #    print('________________________________')
                    #    for j in range(0,len(grouping_field[i])):
                    #        print(grouping_field[i][j])
                    # for i in range(0,len(student_to_be_added_to_group)):
                    #    print(student_to_be_added_to_group[i])
                    for i in range(0, len(student_to_be_added_to_group)):
                        for j in range(0, len(data)):
                            if get_studentid_from_data(j) == student_to_be_added_to_group[i][0]:
                                data[j][0][0] = student_to_be_added_to_group[i][1]
                    # for i in range(0,len(data)):
                    #    print(data[i])
                    groups = [['groups:']]
                    for i in range(1, largest_group_index + 1):
                        empty_group = ['group ' + str(i)]
                        groups.append(empty_group)
                    for i in range(0, len(data)):
                        the_group_index = get_student_group_index_from_data(i)
                        groups[abs(the_group_index)].append(data[i][0])
                    print('-----------------------------------------------------------------------------------------------------------------------------')
                    print('groups:')
                    for i in range(1, len(groups)):
                        print('____________________________________________________________________________________________________')
                        for j in range(0, len(groups[i])):
                            print(groups[i][j])

                    answer=question_mc(['do you wanna save it into a file or just save it?'],['(0)save it into file','(1)no ,just save it! no need to put it into output.txt'])
                    if answer=='0':
                        save=True
                        file_to_be_saved=groups
                    to_teacher_part = True
                #end of {process->teacher part->auto grouping part}



                #end of {process->teacher part}


            #end of {process}

        #start of {output}
        file_rewrite_or_create('grouping_input.txt',str(data))
        if save==True:
            file_rewrite_or_create('grouping_output.txt',str(groups))
        print('----------------------------------------------------------------------------------------------------')
        print('thanks for using')
        #end of {output}
if __name__ == "__main__":
    main()