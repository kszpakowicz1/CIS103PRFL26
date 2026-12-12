
from datetime import *
def inp(): #opens, reads, and prints inputfile: points.txt

    recount = 0
    gcount = 0
    ecount = 0
    ac = 0
    bc = 0
    cc = 0
    dc = 0
    fc = 0
    
    inputfile = 'C:/temp/P11 txtfiles/points.txt'
    outputfile1 = 'C:/temp/P11 txtfiles/grades.txt'
    outputfile2 = 'C:/temp/P11 txtfiles/error.txt'
    infile = open(inputfile, 'r')
    outfile1 = open(outputfile1, 'w')
    outfile2 = open(outputfile2, 'w')
    
    print('file point: ', infile)
    line = ''
    line = infile.readline()
    
    print('\n')
    print('Contents of file: ')
    
    while (line != ''):
        (idn, nm, points) = line.split(',')
        
        recount = recount + 1

        #Look through possible errors(pts)
        try:
            pts = float(points)

        except (ValueError, TypeError):
            errmsg = 'error - points must be numeric'
            glet = 'N/A'
            grade = 'N/A'
            ecount = ecount + 1
            outfile2.write(line.strip() + ',' + errmsg + '\n')

        else:
            if pts > 1000:
                errmsg = 'error - points must be between 0 and 1000'
                glet = 'N/A'
                grade = 'N/A'
                ecount = ecount + 1
                outfile2.write(line.strip() + ',' + errmsg + '\n')
                
            elif pts < 0:
                errmsg = 'error - points cannot be negative'
                glet = 'N/A'
                grade = 'N/A'
                ecount = ecount + 1
                outfile2.write(line.strip() + ',' + errmsg + '\n')
            
            else:
                gcount = gcount + 1
                
                #Grade Logic (only runs for valid points)
                bp = float(1000) #base points
                grade = (pts / bp * 100)
                if grade >= 90 and grade <= 100:
                    glet = 'A'
                    ac = ac + 1
                if grade >= 80 and grade <= 89.9:
                    glet = 'B'
                    bc = bc + 1
                if grade >= 70 and grade <= 79.9:
                    glet = 'C'
                    cc = cc + 1
                if grade >= 60 and grade <= 69.9:
                    glet = 'D'
                    dc = dc + 1
                if grade >= 0 and grade <= 59.9:
                    glet = 'F'
                    fc = fc + 1
                    
                outfile1.write(line.strip() + ',' + glet + '\n')
        
        #Printed results:
        #print(grade)
        #print(glet)
        #print(line)
        #print('IDnumb:' + idn, 'Name:' + nm, 'Points:' + pts)
        
        line = infile.readline()
    infile.close()
    outfile1.close()
    outfile2.close()
    
    print('\n', 'Number of records read: ', recount, '\n')
    print("Number of A's: ", ac)
    print("Number of B's: ", bc)
    print("Number of C's: ", cc)
    print("Number of D's: ", dc)
    print("Number of F's: ", fc)
    print('\n', 'Number of graded records: ', gcount)
    print('\n', 'Number of error records: ', ecount)
    return() 

def P11():
    ans = 'y'
    while (ans.upper() == 'Y'):
        print('\n')
        inp()
        #outgrades()
        #outerror()
        print('\n')
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P11 started at: ',
      datetime.now())
P11()
print('Program P11 ended at: ',
      datetime.now())

