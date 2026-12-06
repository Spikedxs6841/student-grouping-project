# student-grouping-project
For helping students to from groups in the courses they attend

# Workload allocation
### 1.Name:Yu Cheuk San

student id: 14640991

contribution: 

made the whole grouping mode which is the whole thing that will run if your input is 
```bash
python main.py grouping_input.txt
```
the entire code, all the test cases and all used functions of the grouping mode all by myself 
and assisted on merging the  comparing mode and the grouping mode

### 2.Name:Li Ka Tsun

student  id:14640641

contribution:

### 3.Name: Cheng Kwan Chak

student  id: 14645102

contribution: made the output generator part, including students' grouping status and teacher access only's grouping report

### 4.Name:Lam Chi Yan

student  id:14634984

contribution: made the comparing mode, and structures of comparing_input.txt, student.csv, course.csv, output.csv 

### 5.Name:Leong Wai Chun

student  id:14642185

contribution: input

### 6.Name:Ng Kin Sing

student  id:14638528

contribution:weighted similarity comparing with filter, enhance user experience

## How to Run

Run the program from your terminal with the the following bash command:

### For comparing program:
```bash
python main.py comparing_input.txt output.csv
```
This is for a student to compare their attributes with other students attending in the same course, and list out the students in the order of how similar they are, basically helping the student find suitable group members with similar personal attributes.

Note that: comparing_input.txt, student.csv, course.csv, must exist and in the same format as the provided test files.

The flow is:<br>
1, student enters sid<br>
2, print out the student's attributes<br>
3, student chooses to edit their attributes (3-1) or do the comparing (3-2)<br>
&emsp;3-1, student enter their new attributes and return to step 3<br>
&emsp;3-2, student choose which course to do the comparing and go to step 4<br>
4, doing the comparing<br>
5, print result to terminal, and write result to output.csv<br>

### Test case:
#### For the provided test files, after entering S001, the following will show:
```
--- Your Current Attributes ---
sid: S001
name: Alex Smith
work_schedule: 1
deadline_style: 1
communication_freq: 3
meeting_preference: 2
role_initiative: 2

What would you like to do?
1\. Edit my attributes
2\. Choose a course for cosine similarity comparing
3\. Exit
Enter 1, 2, or 3:
```
#### For option 1, the following will show:
```
--- Re-enter Your Attributes ---
Enter new name: 
```
#### After all attributes are entered, the program return to the showing attributes and choosing
#### For option 2, the following will show:
```
--- Your Enrolled Courses ---
1\. COMP2011
2\. COMP2021
3\. MATH1014
4\. ISOM2010
Enter the number of the course you want to select: 
```
#### For 1, the following will show:
```
Calculating similarity for course: COMP2011...

Results saved to output.csv (Highest to Lowest):
SID: S079 | Name: Ivan Cheng | Score: 0.9862
SID: S014 | Name: Nathan Poon | Score: 0.9832
SID: S077 | Name: Gordon Wilson | Score: 0.9762
SID: S071 | Name: Adrian Johnson | Score: 0.9737
SID: S099 | Name: Edwin Cheng | Score: 0.964
SID: S073 | Name: Calvin Chan | Score: 0.9558
SID: S070 | Name: Yuki Yeung | Score: 0.9272
SID: S016 | Name: Patrick Clark | Score: 0.9177
... (not actually shown in terminal, just saving space)
```
#### Then the program will end, and this output is saved to output.csv

### Weighted Similarity Comparing with Filter:
After running normal cosine similarity comparing (Option 2), the program asks `(y/n)` if the student wants to run weighted similarity comparing with a minimum score filter for the selected course.

The flow is:<br>
1. Enter `y` to start `weighted_compare_course()` for the selected course.<br>
2. Enter an importance weight (`1 = Low`, `2 = Medium`, `3 = High`) for each of the 5 attributes.<br>
3. Enter a minimum similarity score (`0.0` to `1.0`) to filter out low matches.<br>
4. `weighted_cosine_similarity()` scales each attribute by its weight and reuses `cosine_similarity_function()` to compute the weighted score.<br>
5. Classmates with `score >= min_score` are sorted from highest to lowest and printed in the terminal.<br>

#### Test Case 1 — Weighted Comparison & Score Filter (`S001`, `COMP2011`):
```text
Do you want to do weighted similarity comparing with filter for COMP2011? (y/n): y

--- Set Importance Weights (1 = Low, 2 = Medium, 3 = High) ---
Weight for work_schedule (1, 2, or 3): 3
Weight for deadline_style (1, 2, or 3): 3
Weight for communication_freq (1, 2, or 3): 1
Weight for meeting_preference (1, 2, or 3): 1
Weight for role_initiative (1, 2, or 3): 2

Enter minimum similarity score to show (0.0 to 1.0, e.g. 0.85): 0.95

=== Weighted Similarity Results (COMP2011) ===
Student: S001 (Alex Smith)
Weights: work_schedule=3, deadline_style=3, communication_freq=1, meeting_preference=1, role_initiative=2
Minimum Score Filter: 0.95
--------------------------------------------------
1. SID: S014 | Name: Nathan Poon | Score: 0.9862
2. SID: S077 | Name: Gordon Wilson | Score: 0.9804
3. SID: S079 | Name: Ivan Cheng | Score: 0.9728
4. SID: S071 | Name: Adrian Johnson | Score: 0.9501
```

#### Test Case 2 — Invalid Input Validation & Edge Case:
- Entering an invalid weight (e.g. `5`) prints `Invalid input! Please enter 1, 2, or 3.` and re-input.
- Entering a non-numeric or out-of-range filter (e.g. `abc` or `1.5`) prints an error message.
- Entering a very high filter (e.g. `0.999`) prints `No classmates met the minimum similarity score.`

#### Return to the menu
After Weighted Similarity Comparing finishes, the program asks Do you want to return to the menu? (y/n):
Entering `y` returns to the main menu so the student can edit attributes, compare another course, or exit.
Entering `n` prints Goodbye! and ends the program.

#### For option 3, the following will show:
```
Goodbye! 
```

### For grouping program(grouping mode, for students to add groupmates to their group and for teachers to start auto grouping to add ungrouped students into the most suitable group available):  
```bash
python main.py grouping_input.txt
```
  ----------------------------------------------------------------------------------------------------
  u may enter the number in the () to proceed
  example:
  ```
  pick an option:
  (0)save and exit
  (1)login
  plz insert a number as your option:
  ```
  if u wanna (save and exit), u may press 0 then press enter in your keyboard
  
 ----------------------------------------------------------------------------------------------------

  TEST CASE for grouping mode !SUCH TEST CASES ONLY WORK ON GROUPING MODE!
  
  copy the text of the test case and paste it into a file named "grouping_input.txt" 
  
  test case 1:

  this test case is made for testihng auto grouping so it contains 25 students
  
  ```bash
  [[[-1, '12345678', 'Amy'], ['ABC123', '1a2b3c'], [1, 2, 3, 4, 5]], [[4, '14640991', 'Brian'], ['A1B2C3', '11aB'], [5, 4, 3, 2, 1]], [[1, '27182818', 'Euler'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[-2, '24681357', 'Newton'], ['F=ma', 'apple tree'], [4, 1, 3, 2, 1]], [[1, '10293847', 'Toby'], ['undertale', 'deltarune'], [3, 3, 2, 2, 1]], [[2, '31415926', 'Ben'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[2, '33334444', 'Ben'], ['333', '444'], [3, 1, 2, 2, 1]], [[1, '10002000', 'Yu'], ['is', 'blind'], [3, 3, 2, 2, 5]], [[1, '41223344', 'Fox'], ['undertale', 'deltarune'], [3, 3, 2, 2, 4]], [[-5, '64392211', 'Luke'], ['sky', 'walker'], [2, 5, 1, 2, 1]], [[-3, '48332291', 'Anakin'], ['sky', 'guy'], [2, 1, 2, 5, 4]], [[2, '04932211', 'Crazy'], ['plants', 'taco'], [4, 1, 4, 4, 1]], [[3, '94332291', 'Dave'], ['vs', 'zombie'], [2, 1, 3, 2, 1]], [[3, '94388251', 'Steve'], ['zombii', 'nut'], [1, 5, 5, 1, 1]], [[5, '19975311', 'Steven'], ['uni', 'verse'], [1, 1, 3, 2, 1]], [[-4, '14532291', 'Ani'], ['bky', 'tuy'], [5, 5, 1, 2, 1]], [[5, '45932211', 'Cran'], ['he', 'bron'], [4, 1, 1, 5, 1]], [[3, '44335491', 'Penny'], ['i work at the cheese cake factory', 'i wanna be an actress'], [2, 1, 3, 2, 1]], [[5, '06499211', 'Steved'], ['from', 'jcps'], [4, 1, 5, 4, 5]], [[4, '09992211', 'Steen'], ['bruuh', 'damn'], [1, 4, 3, 3, 1]], [[4, '74532297', 'Anim'], ['before GTA6', 'is in the past'], [5, 5, 1, 2, 1]], [[3, '45932871', 'Che'], ['d', 'cheese'], [1, 1, 1, 4, 5]], [[2, '99335491', 'u'], ['shall', 'not pass'], [2, 1, 3, 2, 1]], [[5, '00399211', 'k'], ['fine', 'my bad'], [4, 1, 6, 4, 5]], [[4, '09992001', 'San'], ['s', 'i am from under tale'], [1, 4, 3, 3, 1]]]
  ```


  test case 2:

  this test case is made to show the limitation of not being able to merge 2 groups that ain't full into a full group
  the solution to this problem was scraped due to the lack of time

  ```bash
  [[[-1, '12345678', 'Amy'], ['ABC123', '1a2b3c'], [1, 2, 3, 4, 5]], [[0, '14640991', 'Brian'], ['A1B2C3', '11aB'], [5, 4, 3, 2, 1]], [[1, '27182818', 'Euler'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[-2, '24681357', 'Newton'], ['F=ma', 'apple tree'], [3, 3, 2, 2, 1]], [[1, '10293847', 'Toby'], ['undertale', 'deltarune'], [3, 3, 2, 2, 1]], [[2, '31415926', 'Ben'], ['123', 'AbC'], [3, 3, 2, 2, 1]]]
  ```



  if test cases above are used then u may log in as following students 

1. Amy  [[-1, '12345678', 'Amy'], ['ABC123', '1a2b3c'], [1, 2, 3, 4, 5]]
   
student id:
```bash
12345678
```

password:
```bash
ABC123
```
  
invite password:
```bash
1a2b3c
```

2. Brian  [[0, '14640991', 'Brian'], ['A1B2C3', '11aB'], [5, 4, 3, 2, 1]]
   
student id:
```bash
14640991
```

password:
```bash
A1B2C3
```
  
invite password:
```bash
11aB
```

# Usage of AI
The data in student.csv and course.csv is generated with AI, as it will be too annoying for us to type in every data by hand.
