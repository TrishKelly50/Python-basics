#(a)
visitors = []

#(g)
over100 = 0

#(b)
numTimes = int(input("How many records do you wish to store? "))


#(c)
for i in range(numTimes):
    numVisitors = int(input("How many vistors were there? "))
    visitors.append(numVisitors)
    #(g)
    if numVisitors > 100:
        over100 += 1
    
#(d)
print("Number of vistoprs at a time: ", visitors)

#(e)
print("Total number of visitors today: ", sum(visitors))

#(f)
print("The max number of visitors at any time was: ", max(visitors))


# #alternative (g) - can do it all at the end
# over100 = 0
# for visitor in visitors:
#     if visitor > 100:
#         over100 += 1
#
print("The number of timeslots with more than a hundred visitors was: ", over100)
        

