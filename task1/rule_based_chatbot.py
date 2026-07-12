"""
Project 1: Rule-Based AI Chatbot


"""

import random
from datetime import datetime


def get_bot_response(user_input: str) -> str:
    """
    Takes the raw user input, normalizes it, and returns an
    appropriate rule-based response using if-else logic.
    """
    text = user_input.lower().strip()

    # --- Greetings ---
    if text in ("hi", "hello", "hey", "hola", "good morning", "good evening"):
        greetings = [
            "Hello there! How can I help you today?",
            "Hi! Nice to see you.",
            "Hey! What can I do for you?",
        ]
        return random.choice(greetings)

    # --- How are you ---
    elif "how are you" in text:
        return "I'm just a bunch of if-else statements, but I'm doing great! How about you?"

    # --- Name questions ---
    elif "your name" in text:
        return "I'm RuleBot, a simple rule-based chatbot."

    # --- Time ---
    elif "time" in text:
        current_time = datetime.now().strftime("%H:%M:%S")
        return f"The current time is {current_time}."

    # --- Date ---
    elif "date" in text:
        current_date = datetime.now().strftime("%Y-%m-%d")
        return f"Today's date is {current_date}."

    # --- Help ---
    elif "help" in text:
        return ("You can talk to me about: greetings, my name, the time, "
                "the date, or how I'm doing. Type 'bye' or 'exit' to quit.")

    # --- Thanks ---
    elif text in ("thanks", "thank you", "thx"):
        return "You're welcome!"

    # --- Exit commands ---
    elif text in ("bye", "exit", "quit", "goodbye", "see you"):
        return "__EXIT__"

    # --- Fallback / default response ---
    else:
        return "Sorry, I didn't understand that. Type 'help' to see what I can do."


def run_chatbot():
    """
    Runs the chatbot in a continuous loop, reading user input
    and printing the bot's response until an exit command is given.
    """
    print("RuleBot: Hello! I'm a rule-based chatbot. Type 'exit' to quit.")

    while True:
        user_input = input("You: ")

        if user_input.strip() == "":
            print("RuleBot: Please type something.")
            continue

        response = get_bot_response(user_input)

        if response == "__EXIT__":
            print("RuleBot: Goodbye! Have a great day.")
            break

        print(f"RuleBot: {response}")


if __name__ == "__main__":
    run_chatbot()
