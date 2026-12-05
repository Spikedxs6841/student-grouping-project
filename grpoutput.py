import main

# generate report
def genreport(students):
    print('generating report...')
    print('-----------------------------')
    print('grouping status:')
    print('-----------------------------')
    maxgrpno = 0
    for i in range(1, len(students)):
        if students[i][0][0] > students[i - 1][0][0]:
            maxgrpno = students[i][0][0]
    for i in range(1, maxgrpno + 1):
        print('group ' + str(i) + ':')
        if abs(int(students[i][0][0])) == i and students[i][0][0] < 0:
            print("Leader: " + str(students[i][0][2]) + " | " + "SID:" + str(students[i][0][1]))
        if int(students[i][0][0]) == i:
            print("Member: " + str(students[i][0][2]) + " | " + "SID:" + str(students[i][0][1]))

    for i in range(0, len(students)):
        print("Students with no group:")
        if int(students[i][0][0]) == 0:
            print("Name: " + str(students[i][0][2]) + " | " + "SID:" + str(students[i][0][1]))
# --------------------------------------------------------------------------------------------------