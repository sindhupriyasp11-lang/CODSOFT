print("===================================")
print("      RULE BASED CHATBOT")
print("===================================")
print("Type 'bye' to exit the chatbot.\n")

while True:
    user = input("You: ").lower()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am doing great. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: I am a Rule-Based Chatbot.")

    elif user == "who created you":
        print("Bot: I was created as part of an AI internship project.")

    elif user == "help":
        print("Bot: You can ask me greetings, my name, time, or date.")

    elif user == "time":
        from datetime import datetime
        print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))

    elif user == "date":
        from datetime import datetime
        print("Bot: Today's date is", datetime.now().strftime("%d-%m-%Y"))

    elif user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand that question.")
