# Exercise 2: 
# Write a script that reads a list of distance values
#  and prints a driving command for each reading. 
# Use clear thresholds and show a summary at the end.



# List of three readings
read_distance= [9,3,12,67,"error",20,2,34]

# Function to decide action
def decide_action(distance_cm):
    if distance_cm < 20:
        return "STOP"
    elif 20 <= distance_cm < 50:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"

# Counters
stop_count = 0
slow_count = 0
move_count = 0

# Process readings
for i, d in enumerate(read_distance, start=1):
    if not isinstance(d, (int, float)):
        print(f"Reading {i}: invalid -> skipped")
        continue

    action = decide_action(d)
    print(f"Reading {i}: {d} cm -> {action}")

    # Update counters
    if action == "STOP":
        stop_count += 1
    elif action == "SLOW DOWN":
        slow_count += 1
    elif action == "MOVE FORWARD":
        move_count += 1

# Print summary
print(f"STOP: {stop_count}, SLOW DOWN: {slow_count}, MOVE FORWARD: {move_count}")


