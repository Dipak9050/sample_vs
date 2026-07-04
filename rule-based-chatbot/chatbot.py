# Simple Rule-Based Chatbot

print("🤖 ChatBot: Hello! I am your assistant.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("🤖 ChatBot: Hi there! How can I help you?")
    
    elif user_input == "how are you":
        print("🤖 ChatBot: I'm just a program, but I'm doing great!")
    
    elif user_input == "what is your name":
        print("🤖 ChatBot: I am a simple rule-based chatbot.")
    
    elif user_input == "help":
        print("🤖 ChatBot: You can say hello, ask my name, or say bye to exit.")
    
    elif user_input == "bye":
        print("🤖 ChatBot: Goodbye! Have a nice day!")
        break
    
    else:
        print("🤖 ChatBot: Sorry, I don't understand that.")