# Exercise 1
# question1 = input("Do you want to watch some movies?").lower()
# if question1 == "yes":
#     genre = input("What genre do you prefer?").lower()
#     if genre == "comedy":
#         print("Watch the Hangover Trilogy.")
#     else:
#         print("Watch the Top Gun.")
# else:
#     print("Try to watch a TV series.")

# Exercise 2
# userInput = input("Do you want a hotel or a resort?").lower()
# if userInput == "resort":
#     maxPrice = int(input("Max price you want to spend per night:"))
#     if maxPrice >= 350:
#         print("Book six senses resort.")
#     else:
#         print("Go to four seasons.")
# elif userInput == "hotel":
#     print("Go to the nearest Hilton.")
# else:
#     print("The only option is just hotel or a resort!")

# Exercise 3
# productPrice1 = int(input("Enter the first product price:"))
# productPrice2 = int(input("Enter the second product price:"))
# productPrice3 = int(input("Enter the third product price:"))
# 
# if productPrice3 > productPrice1 and productPrice3 > productPrice2:
    # finalPrice = (productPrice1 + productPrice2 + productPrice3)*0.5
    # print(finalPrice)
# elif productPrice1 > productPrice2 and productPrice1 > productPrice3:
    # finalPrice = (productPrice1 + productPrice2 + productPrice3) * 0.34
    # print(finalPrice)
# else:
    # finalPrice = (productPrice1 + productPrice2 + productPrice3)
    # print(finalPrice)

# Exercise 4
cost = int(input("Enter the cost:"))
currentTime = int(input("Enter current time:"))
if currentTime >=7 and currentTime <= 9:
    newTotal = cost * 0.8
    print(newTotal)
elif currentTime >= 10 and currentTime <= 18:
    print(cost)
else:
    print("Sorry, we're close!")