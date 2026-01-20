"""
PART 5 – Mini Project: Robot Patrol Simulation
Create a patrol simulation by combining today’s concepts. 
The robot will patrol through a series of checkpoints, reacting to sensor distances and reporting status.
Requirements
1.	Ask the user how many checkpoints to patrol (1–10).
2.	For each checkpoint, ask for a sensor reading (cm) and store it in a list.
3.	Use a function to decide actions: STOP (< 10 cm), SLOW DOWN (10–14 cm), MOVE FORWARD (>= 15 cm).
4.	Print a full patrol report, showing checkpoint number, distance, and action.
5.	Add error handling for invalid inputs for both checkpoints and sensor reading.
"""


def decide_action(distance):
    """Decide robot action based on distance."""
    if distance < 10:
        return "STOP"
    elif 10 <= distance <= 14:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"


# Ask for number of checkpoints (1–10)
while True:
    try:
        checkpoints = int(input("How many checkpoints to patrol (1-10)? "))
        if 1 <= checkpoints <= 10:
            break
        else:
            print("Please enter a number between 1 and 10.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")

# Collect sensor readings
distances = []

for i in range(1, checkpoints + 1):
    while True:
        try:
            reading = float(input(f"Enter sensor reading for checkpoint {i} (cm): "))
            if reading < 0:
                print("Distance cannot be negative.")
            else:
                distances.append(reading)
                break
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

# Print patrol report
print("\n--- Patrol Report ---")
for i, distance in enumerate(distances, start=1):
    action = decide_action(distance)
    print(f"Checkpoint {i}: Distance = {distance} cm → Action: {action}")
