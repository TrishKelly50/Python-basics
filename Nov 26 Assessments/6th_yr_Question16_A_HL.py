'''Question 16(a) — Customer feedback tracker (40 marks)
Many apps allow users to rate their experience from one to five stars. You have been
asked to develop a program to collect and analyse these ratings.
Open Question16_A_HL.py.
The supplied starter code is:
# Question16_A_HL.py
# Enter your name here:
print("Welcome to my feedback tracker")
ratings = []
For parts (i)–(iv), collect exactly five integer inputs. From part (v) onwards, replace this
with repeated input until -1 is entered.
(i)
[8 marks] Use a loop to ask the user for five integer ratings. Add each entry to the
list ratings and display the list.
Example input: 3, 2, 5, 1, 4
List: [3, 2, 5, 1, 4]
(ii)
[6 marks] Calculate and display the average rating, rounded to two decimal places.
Do not import a library to calculate the average.
Example ratings: [3, 4, 2, 5, 5]
Average: 3.8
(iii)
[9 marks] Count and display the number of five-star ratings. Do not use a list
counting method such as .count().
Example ratings: [3, 4, 5, 2, 5]
Five-star ratings: 2
(iv)
[6 marks] Remove all invalid ratings (less than 1 or greater than 5) from the
results. Display the valid list, its average and the five-star count.
Inputs: 5, 2, 0, 7, 4
Valid list: [5, 2, 4]
Average: 3.67
Five-star ratings: 1
Computer Science | Higher Level | Section C 4
Question 16(a) — continued
(v)
[5 marks] Change the program so that ratings are entered until the user types -1.
Do not store -1. Continue to exclude any other invalid ratings from the results.
Inputs: 2, 5, 1, 4, 2, 7, 2, 5, 0, -1
Valid list: [2, 5, 1, 4, 2, 2, 5]
Average: 3.0
Five-star ratings: 2
(vi)
[6 marks] Display the valid ratings in descending order (highest to lowest).
Inputs: 2, 7, 5, 5, 1, 3, 4, 2, 0, -1
Valid list: [2, 5, 5, 1, 3, 4, 2]
Average: 3.14
Five-star ratings: 2
Descending: [5, 5, 4, 3, 2, 2, 1]
'''



# Question16_A_HL.py
# Student name: ___________________
print("Welcome to my feedback tracker")
ratings = []
# Write your code below.

#(i), commented out for (v)
# for i in range(5):
#     rating = int(input("Please enter an integer rating from 1 to 5: "))
#     ratings.append(rating)
#     
# print("Ratings", ratings)

#(v)
rating = 0
#numFiveStars = 0
while rating != -1:
    rating = int(input("Please enter an integer rating from 1 to 5: "))
    if rating != -1:
        ratings.append(rating)
    else:
        break
    #if rating == 5:
    #    numFiveStars += 1

#(ii)
#avgRating = sum(ratings)/5
numRatings = len(ratings)
#NB prevent division by 0
if numRatings == 0:
    avgRating = 0
else:
    avgRating = sum(ratings)/numRatings

print("Average: ", round(avgRating, 2))


#(iii)
numFiveStars = 0
for rating in ratings:
    if rating == 5:
        numFiveStars += 1
print("Number of 5 star ratings = ", numFiveStars)

#(iv) - record the invalid ratings and remove them
# nb could also just create new list with only valid ratings in it.
validRatings = ratings.copy()
invalidRatings = []
for rating in validRatings:
    if rating < 1 or rating > 5:
        invalidRatings.append(rating)


for rating in invalidRatings:
    validRatings.remove(rating)

print("Valid Ratings: ", validRatings)
numValid = len(validRatings) 
if numValid == 0:
    avgRating = 0
else:
    avgRating = sum(validRatings)/len(validRatings)

print("Average: ", round(avgRating, 2))



#(vi)
validRatings.sort(reverse=True)
print("Valid Ratings in descending order: ", validRatings)
