#  =====================================================
#   BASIC CHATBOT — CodeAlpha Python Internship Task 4
#   Author: Karthikasri L  |  ID: CA/DF1/125974
#  =====================================================

import random


def get_response(user_input):
    """Return a predefined reply based on the user's input."""

    user_input = user_input.lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey", "hii", "helo"]:
        return random.choice(["Hi there! 😊", "Hello! How can I help you?", "Hey! Nice to see you."])

    # How are you
    elif "how are you" in user_input:
        return "I'm doing great, thank you for asking! How about you?"

    elif "i am fine" in user_input or "i'm fine" in user_input or "good" in user_input:
        return "That's wonderful to hear! 😊"

    # Name related
    elif "your name" in user_input:
        return "I'm a simple chatbot created for the CodeAlpha Python Internship!"

    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().title()
        return f"Nice to meet you, {name}!"

    # Help
    elif "help" in user_input:
        return "I can chat with you! Try saying hello, how are you, your name, or bye."

    # Thanks
    elif "thank" in user_input:
        return "You're most welcome! 😊"

    # Time / date (simple static reply since no real-time check needed)
    elif "time" in user_input:
        return "Sorry, I can't check the real time, but I hope you're having a great day!"

    # What can you do
    elif "what can you do" in user_input:
        return "I can have a simple conversation with you using predefined replies!"

    # Goodbye
    elif user_input in ["bye", "goodbye", "see you", "exit", "quit"]:
        return "Goodbye! Have a great day ahead! 👋"

    # Default — unknown input
    else:
        return "Sorry, I didn't understand that. Try saying hello, how are you, or bye."


def chatbot():
    """Main chatbot loop."""
    print("=" * 50)
    print("        🤖 Welcome to SimpleBot! 🤖")
    print("=" * 50)
    print("Type 'bye' or 'exit' anytime to end the chat.\n")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print(f"Bot: {response}")

        # End chat if user says bye/exit/quit
        if user_input.lower().strip() in ["bye", "goodbye", "see you", "exit", "quit"]:
            break


# Run the chatbot
if __name__ == "__main__":
    chatbot()
