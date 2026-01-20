# Exercise 3:
# Create a file navigate_path.py. Ask the user for 5 distances (cm) and store them in a list. 
# Use a decision function to print actions for each distance.

#def decision_maker (distances)
#    if distances < 10



def decide_action(distance):
    if distance < 10:
        return "STOP"
    elif distance < 15:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"

distances = [22, 14, 20, 6, 12]
for d in distances:
    print(f"{d} cm: {decide_action(d)}")
