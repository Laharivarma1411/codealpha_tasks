def basic_chatbot():
    """
    A simple rule-based chatbot that responds to greetings, inquiries, and goodbyes.
    """
    print("Chatbot: Hello! I'm a simple chatbot. You can say 'hello', 'how are you', or 'bye'.")

    # This loop keeps the chatbot running
    while True:
        # Get input from the user and convert it to lowercase
        user_input = input("You: ").lower()

        # Check for predefined inputs and provide a response
        if user_input == "hello":
            print("Chatbot: Hi!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break  # Exit the loop to end the program
        else:
            print("Chatbot: I'm sorry, I don't understand that.")

# Call the function to start the chatbot
basic_chatbot()
