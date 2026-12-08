'''
Open Question16_B_HL.py. This is a separate program. Ratings of 1 or 2 are negative; 3
is neutral; 4 or 5 are positive. Continue accepting ratings until the user types done.
Ignore invalid ratings.
# Question16_B_HL.py
# Enter your name here:
(i)
[10 marks] Create lists named positive_reviews and negative_reviews. Add ratings
to the appropriate list and display both lists when input ends. Keep neutral ratings
separately (for example in neutral_reviews) so that later calculations include them.
Inputs: 1, 4, 3, 2, 5, done
Negative: [1, 2]
Positive: [4, 5]
(ii)
[9 marks] Compare the number of positive and negative reviews. If positive
reviews are greater, display User satisfaction is high. If negative reviews are greater,
display User satisfaction is low. If the counts are equal, display User satisfaction is
balanced. Neutral reviews are not included in this comparison.
(iii)
[8 marks] Calculate the percentage of all valid reviews that are positive, rounded
to two decimal places. Include neutral reviews in the total number of reviews.
Inputs: 5, 4, 3, 5, 2, 1, 4, 2, 4, 5, 3, 3, done
Positive: 6 of 12
Positive percentage: 50.0%
(iv)
[5 marks] Display a horizontal bar chart showing the number of each star rating
from 1 to 5. Print one asterisk (*) for each review.
Inputs: 1, 2, 2, 3, 4, 4, 5, done
1-star rating: *
2-star rating: **
3-star rating: *
4-star rating: **
5-star rating: *
(v)
[8 marks] Define a function called summary_report() that calculates and prints the
average of all valid reviews, including neutral reviews, rounded to two decimal places.
Call the function at the end of your program.
Inputs: 5, 3, 5, 2, 1, 5, 3, 2, 2, 4, 1, 2, 3, done
Average: 2.92


'''



# Question16_B_HL.py
# Student name: ___________________
# Write your code below.

# create empty lists
positive_reviews = []
negative_reviews = []
neutral_reviews = []

reviewCount = 0

# function definition 
def summary_report():
    #NB prevent division by 0
    if len(allReviews) == 0:
        print("Average: 0")
    else:
        print("Average:", round(sum(allReviews)/len(allReviews), 2)) 


# continue until 'break' is called
# be careful you don't end up with an infinite loop
while True:
    
    rating = input("add your rating: ")
    
    if rating.isalpha():
        # if 'done' then exit the while
        if rating == "done":
            break
        # if not a number and not 'done' then exit this iteration of the while
        else:
            continue
    else:
        rating = int(rating)
        
    # neagtive ratings 
    if rating == 1 or rating == 2:
        negative_reviews.append(rating)  
    # neutral ratings
    elif rating == 3:
        neutral_reviews.append(rating)
    # positive ratings
    #elif rating == 4 or rating == 5:
    elif rating in (4,5):
        positive_reviews.append(rating)
    # number not in 1-5
    else:
        continue
    
    # add 1 to review total 
    reviewCount += 1
    
# print the lists
print("negative_reviews", negative_reviews)  
print("positive_reviews", positive_reviews)
print("neutral_reviews", neutral_reviews)

# user satisfaction
uSat = "low"
neg = len(negative_reviews)
pos = len(positive_reviews)
if neg > pos:
    uSat = "low"
elif neg < pos:
    uSat = "high"
else:
    uSat = "balanced"
   
print("User Satisfcation is ", uSat)

print("reviewCount = ", reviewCount)

#NB prevent division by 0
if reviewCount == 0:
    print("positive percentage: 0%")
else:
    print("positive percentage:", round((pos/reviewCount)*100, 2), "%")

# list of all reviews
allReviews = negative_reviews + positive_reviews + neutral_reviews

print(allReviews)
print(allReviews.count(1))


# different ways of doing it 
print("1-star rating: ", end = "")
# print("*" * allReviews.count(1))
for i in range(allReviews.count(1)):
    print("*", end="")

print("") #- only if using the for loop just before it
print("2-star rating: ", end = "")
print("*" * allReviews.count(2))

#print("3-star rating: ", end = "")
#print("*" * allReviews.count(3))
print("3-star rating:","*" * allReviews.count(3))

print("4-star rating: ", end = "")
print("*" * allReviews.count(4))

print("5-star rating: ", end = "")
print("*" * allReviews.count(5))

# call the function
summary_report()



