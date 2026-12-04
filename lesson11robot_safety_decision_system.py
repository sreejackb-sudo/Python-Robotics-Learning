battery = int(input("Enter robot battery percentage: "))
distance = float(input("Enter the distance covered by the robot: "))

if battery >= 20:
    if distance >=20:
        print("Battery sufficient")
        print("Robot can move")
        print("Path is clear")
    else:
        print("Robot should stop")
        print("Obstacle detected")
else:
    print("Low battery")
    print("Robot cannot move")