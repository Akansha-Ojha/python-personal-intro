# personal_intro.py

def main():
    """
    A simple program to ask for user details and print a welcome message.
    """
    
    # --- Step 1: Get User Input ---
    # We use input() to prompt the user and variables to store the data.
    print("--- Let's get to know you! ---")
    name = input("What is your name? ")
    age = int(input("How old are you? "))
    hobby = input("What is your favorite hobby? ")

    # --- Step 2: Display Welcome Message ---
    # Using print() with formatting to make it look nice.
    # The 'f' before the string allows us to insert variables directly using {}.
    print(f"🎉 Welcome, {name}! 🎉")
    
    print(f"It's great to meet you.")
    print(f"I see that you are {age} years old.")
    print(f"And it's awesome that you love {hobby}!")

# Execute the main function
if __name__ == "__main__":
    main()