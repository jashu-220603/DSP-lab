import nltk
from nltk.tokenize import word_tokenize
import random
        
def greet():
    print("ChatBot:Hello!.. how can i help you..?")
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
        "help":"I'm didn't have that much knowledge to help you..sorry!"
    }
    
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs ",
        "Why did Python break up with Java? Too many classes ",
        "Why do hackers wear hoodies? To stay anonymous "
    ]

    quotes = [
        "Stay hungry, stay foolish.",
        "Discipline beats motivation.",
        "Silence and consistency build empires."
    ]
    tokens = word_tokenize(user_input.lower())
    for word in tokens:
        if word in responses:
            return responses[word]

        if word == "joke":
            return random.choice(jokes)

        if word == "quote":
            return random.choice(quotes)
        
    return "Sorry i can't understand that. can you rephrase it again..?"
def ChatBot():
    greet()
    while True:
        user_input=input("User:").lower()
        response = get_response(user_input)
        print("ChatBot:",response)
        if "bye" in user_input:
            break
ChatBot() 
