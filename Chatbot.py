def chatbot():
    print("AI: Hello! I am your assistant. How can I help you today?")
    print("(Type 'exit' to close the chat)\n")
    
    while True:
        user = input("You: ").lower().strip()
        
        if 'exit' in user:
            print("AI: Goodbye! Have a great day.")
            break
        elif 'how are you' in user:
            print("AI: I am doing great! How about you?")
        elif 'name' in user:
            print("AI: My name is InternBot, created for this internship project.")
        elif 'help' in user:
            print("AI: Sure, please let me know how I can assist you.")
        else:
            print("AI: That sounds interesting! Is there anything else you would like to ask?")

if __name__ == "__main__":
    chatbot()