# safe_navigation.py

# Get number of checkpoints
while True:
    try:
        checkpoints = int(input("How many checkpoints? "))
        if checkpoints < 1:
            print("Please enter a number that is at least 1.")
        else:
            break
    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Collect distances
distances = []

for i in range(1, checkpoints + 1):
    while True:
        try:
            distance = float(input(f"Enter distance for checkpoint {i} in cm: "))
            distances.append(distance)
            break
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

print(f"Distances recorded: {distances}")
