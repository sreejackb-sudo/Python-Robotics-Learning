Robot_name=input("Enter the name of the robot:")
Weight=int(input("Enter weight:"))
Battery=int(input("Batttery current(%):"))
Battery_used=int(input("Battery used(%):"))
remaining= Battery-Battery_used
print("\n---robot details---")
print("Robot name is:",Robot_name)
print("Weight:", Weight, "kg")
print("Remaining Battery:", remaining, "%")