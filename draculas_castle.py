# ==========================================
# Dracula's Castle
# ==========================================

#Story Beginning Narrative
def start_adventure():
    #NARRATIVE
    print("""It is 1897. You have been hired as an assistant to a young English solicitor who has been corresponding with a Transylvanian nobleman, Count Dracula. \nYour employer has traveled to Transylvania in order to finalize the purchase of some property, but he has stopped sending letters. \nConcerned, you travel to Count Dracula's home in the Carpathian Mountains to find him. \nFollowing an long and arduous journey through the mountains, you arrive at the door of an ancient castle.""")
    
    #DECISION POINT: How do you enter?
    print("\nHow do you enter the castle?")
    print("\t1. Knock on the door.") #1A
    print("\t2. Look for another entrance.") #1B

    #handle user choice
    choice = get_choice()

    #CHOICES/RESULTS
    #1. Knock on the door -> dinner_invitation
    if choice == 1:
        #NARRATIVE: Count answers door
        print("The door is answered by a strange, pale man. The Count himself. Politely, he invites you to in and offers you dinner.")
        
        #RESULT
        dinner_invitation()
        
    #2. Look for another entrance -> explore_servants_quarters()
    elif choice == 2:
        #NARRATIVE: search for entrance
        print("You search along the north side of the castle, and find a small door hidden by creeping vines that opens into servant's quarters that appear to be long abandoned.")
        
        #RESULT
        explore_servants_quarters()

    #user types invalid option, loop/restart adventure
    # else:
    #     print("That isn't a valid choice. Try again.")
    #     start_adventure()


# Story Functions grouped by parts for now
# ======================== PART 1 =========================================
# PART 1 - The Count's invitation
def dinner_invitation():

    #DECISION POINT: Accept invitation to eat?
    print("\nDo you accept his invitation to eat?")
    
    #CHOICES
    print("\t1. Accept his invitation.")
    print("\t2. Politely decline and ask about your employer.")
    
    #user input
    choice = get_choice()

    #RESULTING NARRATIVES 1 and 2
    if choice == 1:
        print("\nThe Count serves an elaborate meal, but strangely, he does not eat anything himself. When you ask about your employer, he claims he has already departed for England.")

    elif choice == 2:
        print("\nThe Count's expression changes. He tells you that your employer is resting and that you should not concern yourself with him.")

    # move to part 2: Night Exploration
    night_exploration()


# PART 1 - Exploring the servants' quarters
def explore_servants_quarters():

    # DECISION POINT: Investigate?
    print("\nWhat would you like to investigate?")
    
    #CHOICES
    print("\t1. The locked library.")
    print("\t2. The staircase leading up to the tower.")

    #call get_choice()
    choice = get_choice()

    #RESULT NARRATIVES 1 and 2
    if choice == 1:
        print("\nYou manage to find a way into the library. Dusty journals and ancient books line the walls. One journal describes several visitors who mysteriously disappeared after visiting the Count.")

    elif choice == 2:
        print("\nYou climb the narrow staircase and discover a room filled with moldy coffins. One of them has fresh scratches on the inside.")

    # move on to part 2: Night Exploration
    night_exploration()

# ======================== PART 2 =========================================
# PART 2. Exploring the castle at night
def night_exploration():

    #NARRATIVE
    print("\nNight falls and the silence in the castle is unsettling. You hear strange footsteps outside your room and you think you hear someone calling your name.")
    print("You realize you are not alone in the castle.")

    #DECISION POINT
    print("\nWhat do you do?")
    
    #CHOICES
    print("\t1. Hide and observe.")
    print("\t2. Investigate the footsteps.")

    choice = get_choice()

    #RESULT NARRATIVES
    if choice == 1:
        print("\nYou quickly hide behind a heavy curtain. Moments later...the Count enters the room. Pausing, he looks directly toward your hiding place, and smiles before leaving.")

    elif choice == 2:
        print("\nCautiously, you climb the staircase. At the top, you see the Count moving along the corridor. Before you can hide, he turns and notices you.")

    #NARRATIVE
    print("\nYou realize you need to discover what the Count is hiding...")
    # TODO add next step


# Helper functions
# handle user input...
def get_choice():
    while True:
        try:
            # must be int. must be 1 or 2
            choice = int(input("Enter your choice: "))
            
            if choice in [1, 2]:
                #return valid choice to function
                return choice
            else:
                print("Please choose 1 or 2.")
                
        #ValueError, restart loop to let user try again
        except ValueError:
            print("Invalid input. Please enter a number.")

# main function
def main():
    start_adventure()

# Program entry point
if __name__ == "__main__":
    main()

