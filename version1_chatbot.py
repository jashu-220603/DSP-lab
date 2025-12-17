def greet_user():
    print("🤖 Chatbot: Hello! I'm your friendly chatbot.")
    print("🤖 Chatbot: You can talk to me. Type 'bye' to exit.\n")


def get_response(user_input):
   responses = {
        "hi":"Hi!.. Nice to meet you",
        "hello":"Hello.. how can i help you?",
        "how are you": "I'm fine what about you..",
        "good": "As I expected..",
        "thanks": "Ur welcome dude..",
        "bad": "sorry to hear that,please reprase it",
        "whats up":"something can't expressable dude.. Its all about LOVE..",
        "bye":"Bye see you soon..",
        "help":"I didn't have that much knowledge to help you..sorry!"
    }
   for keyword in responses:
        if keyword in user_input:
            return responses[keyword]
   return "Sorry, I didn't understand that. Can you rephrase?"


def chatbot():
    greet_user()

    while True:
        user_input = input("You: ").lower()

        response = get_response(user_input)
        print("🤖 Chatbot:", response)

        if "bye" in user_input:
            break

chatbot()
