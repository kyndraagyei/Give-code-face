#Trotro Fare Estimator
#This program which is strictly for students attending Ashesi University estimates the fare for a Trotro ride based on distance and the time of day.

print("Welcome!")
#Lines 6-11 ask the user if they are a student of Ashesi University, if they are not, the program ends.
verify_student = input("Are you a student of Ashesi University?")
if verify_student == "yes" or verify_student == "Yes" or verify_student == "YES":
    print("You are eligible to use this fare estimator!")
else: 
    print("Sorry, this fare estimator is strictly for students of Ashesi University.")
    exit()
#Lines 13-20 ask the user to input the distance of their trip in kilometers, and checks if the input is valid. The try/except catches any non-numeric input and the if statement checks if the distance is within the valid range of 0 to 100 kilometers. If the input is invalid, the program ends.
try:
    distance = float(input("Enter the distance of your trip in kilometers: "))
except ValueError:
    print("Invalid input, please enter a number, for example 7.5 or 15")
    exit()
if distance <= 0 or distance > 100:
    print("Please enter a distance between 0 and 100 kilometers. Fares for trips over 100 kilometers are not estimated by this program.")
    exit()
#Lines 22-28 assign a fare based on the distance of the trip input by the user.   
else:
    if distance > 0 and distance <= 10:
        fare = 5.00
    elif distance <= 20:
        fare = 10.00
    else:
        fare = 20.00
#Lines 30-39 tells the user the peak and off-peak times and asks if it is peak time. If it is, fare is increased by 50% and a student discount of 40% is applied. If it is not then fare remains the same and a student discount of 20% is applied. The final fare is then printed to the user.        
print("Peak time is from 6:00 AM to 9:00 AM and 4:00 PM to 7:00 PM. Off-peak time is from 9:00 AM to 4:00 PM and 7:00 PM to 6:00 AM.")
peak = input("Is it the trip during peak time?")
if peak == "yes" or peak == "Yes" or peak == "YES":
    est_fare = fare * 1.5
    f_fare = est_fare - (0.40*est_fare)
    print("You've been given a student discount of 40%, your final fare is: GHS", round(f_fare, 2))
elif peak == "no" or peak == "No" or peak == "NO":
    est_fare = fare
    f_fare = est_fare - (0.20*est_fare)
    print("You've been given a student discount of 20%, your final fare is: GHS", round(f_fare, 2))
#Lines 41-43 catch any invalid input for the peak time question and ends the program if the input is invalid.
else:
    print("Invalid input, please enter a Yes or No.")
    exit()
print("Thank you for using the Trotro Fare Estimator!")