
# Exercise 1: 
# Create a function in VS Code called robot_actions.py
#  that takes a robot’s name and number of turns, 
# then prints a turning sequence. Call the function 
# twice for two different robots. 


def robot_turn (name,turns):
    print (f"Hello {name},is starting turning")
    for i in range (turns):
        print(f"turn{i+1}complete")

robot_turn ("Robot1",3)
robot_turn ("Robot2", 5)

