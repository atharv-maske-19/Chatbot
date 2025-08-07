def get_response(user_msg: str) -> str:
    """
    Map exact inputs to fixed replies.
    If input isn't recognized, ask user to rephrase.
    """
    user = user_msg.strip().lower()
    if user in ("hello", "hi"):
        return "Hi!"
    elif user == "how are you":
        return "I'm fine, thanks!"
    elif user == "bye":
        return "Goodbye!"
    else:
        return "I didn’t understand that. Can you rephrase?"

def chatbot():
    """
    Run continuous chat loop until user says "bye".
    """
    print("Chatbot: Hi! I am your rule-based chatbot. (Type 'bye' to exit)")
    while True:
        inp = input("You: ")
        reply = get_response(inp)
        print("Chatbot:", reply)
        if inp.strip().lower() == "bye":
            break

if __name__ == "__main__":
    chatbot()
