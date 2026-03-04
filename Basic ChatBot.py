print("Simple Chatbot")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there! ")
    
    elif user_input == "how are you":
        print("Bot: I am fine! How are you?")
    
    elif user_input == "your name":
        print("Bot: I am a Simple Python Chatbot.")
    
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day ")
        break
    
    else:
        print("Bot: Sorry, I don't understand that.")