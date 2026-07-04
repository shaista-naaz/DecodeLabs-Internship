chat_history = []
name = ""

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended.")
        break

    chat_history.append(user_input)

    if "my name is" in user_input.lower():
        name = user_input[11:]
        print("Bot: Nice to meet you,", name)

    elif "what is my name" in user_input.lower():
        if name != "":
            print("Bot: Your name is", name)
        else:
            print("Bot: I don't know your name yet.")

    else:
        print("Bot: You said:", user_input)

    print("History:", chat_history)