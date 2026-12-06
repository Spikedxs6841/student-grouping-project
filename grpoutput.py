import main
      
# generate report
def genreport(students):
    print('generating report...')
    print('-----------------------------')
    print('grouping status:')
    print('-------------------------------------------')
    print('|')
    maxgrpno = 0
    for i in range(len(students)):
        if students[i][0][0] > maxgrpno:
            maxgrpno = students[i][0][0]
    for i in range(1, maxgrpno + 1):
        print('| Group ' + str(i) + ':')
        for j in range(len(students)):
            if int(abs(students[j][0][0])) == i and int(students[j][0][0]) < 0:
                print("| Leader: " + str(students[j][0][2]) + " | " + "SID: " + str(students[j][0][1]))
            if int(students[j][0][0]) == i:
                print("| Member: " + str(students[j][0][2]) + " | " + "SID: " + str(students[j][0][1]))
        print('|')

    print("| Students with no group:")
    for i in range(0, len(students)):
        if int(students[i][0][0]) == 0:
            print("| Name: " + str(students[i][0][2]) + " | " + "SID: " + str(students[i][0][1]))
    print('-------------------------------------------')
# --------------------------------------------------------------------------------------------------