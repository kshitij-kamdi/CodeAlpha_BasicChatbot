# Basic Chatbot
def get_response(user_input):
    """
    Function to get a response based on user input.
    Uses if-elif statements to match user input with predefined replies.
    """
    user_input = user_input.lower().strip()
    
    if user_input in ["hello", "hi", "hey", "greetings"]:
        return "Hi there! How can I help you today?"
    
    elif user_input in ["how are you", "how are you?", "how's it going"]:
        return "I'm fine, thanks for asking! How are you doing?"
    
    elif user_input in ["what's your name", "who are you", "what is your name"]:
        return "I'm a simple chatbot created to assist you!"
    
    elif user_input in ["bye", "goodbye", "see you", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    
    elif user_input in ["help", "what can you do"]:
        return "I can respond to greetings and simple questions. Try saying 'hello', 'how are you', or 'bye'!"
    
    elif user_input == "":
        return "Please say something!"
    
    else:
        return "I'm not sure how to respond to that. Can you try something else?"


def is_exit_command(user_input):
    """
    Function to check if the user wants to exit the chatbot.
    """
    exit_commands = ["bye", "goodbye", "see you", "exit", "quit"]
    return user_input.lower().strip() in exit_commands


def run_chatbot():
    """
    Main function to run the chatbot.
    Uses a loop to keep the chatbot running until user exits.
    """
    print("=" * 50)
    print("Welcome to the Simple Chatbot!")
    print("Type 'help' for assistance or 'bye' to exit.")
    print("=" * 50)
    print()
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        
        response = get_response(user_input)
        print(f"Bot: {response}")
        print()
        
        if is_exit_command(user_input):
            print("Chatbot ended. Thank you for chatting!")
            break


if __name__ == "__main__":
    run_chatbot()
