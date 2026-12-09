# Nested if statements
#example - include Trace Table
#1
marks = 90
attendance = 87

if marks >= 90:
    if attendance >= 85:
        print("Scholarship Approved")
    else:
        print("Attendance requirement not met")
else:
    print("Marks requirement not met")

#2
username = "Emma"
password = "python123"

if username == "Emma":
    if password == "python123":
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("Invalid Username")
    
#3    
purchase_amount = 1200
premium_member = True

if purchase_amount >= 1000:
    if premium_member:
        print("25% Discount Applied")
    else:
        print("10% Discount Applied")
else:
    print("No Discount")


# Nested For statements

#4
for i in range(1,6): 
    
    for j in range(1,6):
        #print i x j = i*j
        print(i, "x", j, "=", i*j)
  
#alternative 4
for number in range(1, 6):
    for multiplier in range(1, 6):
        answer = number * multiplier
        print(number, "x", multiplier, "=", answer)
    print()

#5        
for row in range(1,6):
    
    for number in range(1,row+1):
        print(number, end='')
    print()    
    
#6
for row in range(5,0,-1):
    print(row)

#7
for row in range(5,0,-1):
    print("*" * row)
  
#8
for row in range(5,0,-1):
    for col in range(row):
        print("*",end='')
    print()
    
#9  
line_to_print = ''
for i in range (1, 10):
    for j in range (0, 9):
        line_to_print += str(i)
    print(line_to_print)
    line_to_print = ''

#10
for row in range(1,6):
    
    for number in range(1,row+1):
        print(row, end='')
    print()    



# Nested While loops

#11
i = 1
while i < 10:
    j = 1
    while j < 10:
        print(i, "*", j, "=", i*j)
        j += 1
    i += 1

# Nested mixed For and While loops

#12
students = ["Emma", "Daniel"]
subjects = ["Math", "Science", "English"]

for student in students:
    index = 0
    while index < len(subjects):
        print(student, "-", subjects[index])
        index += 1


#13
# NB break in an inner loop only exits the inner loop
for i in range(1, 6):
    for j in range(1, 11):
        if i == j:
            break
            #continue   continue just goes straight to the next iteration
        print(i, "*", j, "=", i * j)
    print()


#infinite loops!! Beware
#14
i = 10
while i > 5:
   print(i)
   i += 1
   
   
while True:
    print("Hi")


#15
# While...else
names = ["Jane", "John", "Matt", "Emily"]
name_to_search = "Johnny"
i = 0
while i < len(names):
    if name_to_search == names[i]:
        print("Name found!")
        break
    i += 1
else:
    print("Name not found!")  #executes only after the while has completed (fully)
    
    
#16 Square pattern
    for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()
    
#17 Right angle triangle
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
    
#18 multiplication table (using tabs)
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end="\t")
    print()
    
#19 Nested loop with conditional (if)
for i in range(1, 6):
    for j in range(1, 6):

        if i == j:
            print("X", end=" ")
        else:
            print("O", end=" ")

    print()
    