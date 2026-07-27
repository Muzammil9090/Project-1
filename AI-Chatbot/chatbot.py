# Rule-Based AI Chatbot Welcome Message

print("🤖 Welcome to Rule-Based AI Chatbot")
print("Type 'exit' or 'bye' to end the chat.\n")

# Requirement: Continuous Loop using Control Flow
while True:

    # Take user input
    user = input("You: ").strip().lower()

    # Rule-Based greeting response using if-elif-else
    if user == "hi" or user == "hello":
        print("Chatbot: Hello! Welcome!")

    # Rule-Based Response
    elif user == "how are you":
        print("Chatbot: I am fine. Thank you!")

    # Rule-Based Response
    elif user == "what is your name":
        print("Chatbot: My name is Rule-Based AI Chatbot.")

    # Rule-Based Response
    elif user == "who made you":
        print("Chatbot: I was created using Python.")

    # Rule-Based Response
    elif user == "what can you do":
        print("Chatbot: I can answer simple predefined questions.")

    
    elif user == "bye" or user == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Rule-Based Default Response
    else:
        print("Chatbot: Sorry! I don't understand your question.")