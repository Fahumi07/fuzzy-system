import random

def get_greeting(name):
    """Generates a random, friendly greeting for the user."""
    greetings = [
        f"Hello, {name}! Welcome to my GitHub repository.",
        f"Hey there, {name}! Thanks for checking out my code.",
        f"Greetings, {name}! The code is running perfectly.",
        f"Hi {name}, hope you have a fantastic day ahead!"
    ]
    return random.choice(greetings)

def main():
    print("--- GitHub Demo Program ---")
    user_name = input("Enter your name: ")
    
    if user_name.strip() == "":
        user_name = "Anonymous Developer"
        
    greeting_message = get_greeting(user_name)
    print("\n" + greeting_message)
    print("-" * 27)

if __name__ == "__main__":
    main()
