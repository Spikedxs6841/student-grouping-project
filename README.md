# student-grouping-project
For helping students to from groups in the courses they attend

# Workload allocation
### 1.Name:Yu Cheuk San

student id: 14640991

contribution: made the whole grouping mode and all used functions in grouping mode

### 2.Name:Li Ka Tsun

student  id:14640641

contribution:

### 3.Name: Cheng Kwan Chak

student  id: 14645102

contribution: made the output nand test in code

### 4.Name:Lam Chi Yan

student  id:14634984

contribution: made the comparing mode, and structures of comparing_input.txt, student.csv, course.csv, output.csv 

### 5.Name:Leong Wai Chun

student  id:14642185

contribution: input

### 6.Name:Ng Kin Sing

student  id:14638528

contribution:weighted similarity comparing with filter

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

  if u wanna login as teacher:
  1.choose login
  
  2.enter 
  ```bash
  Brian_University
  ```
  which acts as a username passcode for all teachers
  
  2.enter 
  ```bash
  i am a teacher
  ```
  which acts as a password passcode for all teachers

  ----------------------------------------------------------------------------------------------------

  TEST CASE for grouping mode
  copy the text inside the following text of the test case and paste it into a file named "grouping_input.txt" then run on the grouping mode
  
  test case 1:
  
  ```bash
  [[[-1, '12345678', 'Amy'], ['ABC123', '1a2b3c'], [1, 2, 3, 4, 5]], [[4, '14640991', 'Brian'], ['A1B2C3', '11aB'], [5, 4, 3, 2, 1]], [[1, '27182818', 'Euler'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[-2, '24681357', 'Newton'], ['F=ma', 'apple tree'], [4, 1, 3, 2, 1]], [[1, '10293847', 'Toby'], ['undertale', 'deltarune'], [3, 3, 2, 2, 1]], [[2, '31415926', 'Ben'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[2, '33334444', 'Ben'], ['333', '444'], [3, 1, 2, 2, 1]], [[1, '10002000', 'Yu'], ['is', 'blind'], [3, 3, 2, 2, 5]], [[1, '41223344', 'Fox'], ['undertale', 'deltarune'], [3, 3, 2, 2, 4]], [[-5, '64392211', 'Luke'], ['sky', 'walker'], [2, 5, 1, 2, 1]], [[-3, '48332291', 'Anakin'], ['sky', 'guy'], [2, 1, 2, 5, 4]], [[2, '04932211', 'Crazy'], ['plants', 'taco'], [4, 1, 4, 4, 1]], [[3, '94332291', 'Dave'], ['vs', 'zombie'], [2, 1, 3, 2, 1]], [[3, '94388251', 'Steve'], ['zombii', 'nut'], [1, 5, 5, 1, 1]], [[5, '19975311', 'Steven'], ['uni', 'verse'], [1, 1, 3, 2, 1]], [[-4, '14532291', 'Ani'], ['bky', 'tuy'], [5, 5, 1, 2, 1]], [[5, '45932211', 'Cran'], ['he', 'bron'], [4, 1, 1, 5, 1]], [[3, '44335491', 'Penny'], ['i work at the cheese cake factory', 'i wanna be an actress'], [2, 1, 3, 2, 1]], [[5, '06499211', 'Steved'], ['from', 'jcps'], [4, 1, 5, 4, 5]], [[4, '09992211', 'Steen'], ['bruuh', 'damn'], [1, 4, 3, 3, 1]], [[4, '74532297', 'Anim'], ['before GTA6', 'is in the past'], [5, 5, 1, 2, 1]], [[3, '45932871', 'Che'], ['d', 'cheese'], [1, 1, 1, 4, 5]], [[2, '99335491', 'u'], ['shall', 'not pass'], [2, 1, 3, 2, 1]], [[5, '00399211', 'k'], ['fine', 'my bad'], [4, 1, 6, 4, 5]], [[4, '09992001', 'San'], ['s', 'i am from under tale'], [1, 4, 3, 3, 1]]]
  ```


  test case 2:

  ```bash
  [[[-1, '12345678', 'Amy'], ['ABC123', '1a2b3c'], [1, 2, 3, 4, 5]], [[0, '14640991', 'Brian'], ['A1B2C3', '11aB'], [5, 4, 3, 2, 1]], [[1, '27182818', 'Euler'], ['123', 'AbC'], [3, 3, 2, 2, 1]], [[-2, '24681357', 'Newton'], ['F=ma', 'apple tree'], [3, 3, 2, 2, 1]], [[1, '10293847', 'Toby'], ['undertale', 'deltarune'], [3, 3, 2, 2, 1]], [[2, '31415926', 'Ben'], ['123', 'AbC'], [3, 3, 2, 2, 1]]]
  ```

  
