# Real-time Chatbot using Python

import datetime
import time

name = input("Please enter your name: ")
present_Hour = datetime.datetime.now().hour

if 5<= present_Hour < 12:
    print("Good Morning! 🌞", name)
elif 12 <= present_Hour < 17:
    print("Good Afternoon! 🌤️", name)
elif 17 <= present_Hour < 20:
    print("Good Evening! 🌆", name)
else:
    print("Good Night! 🌙", name)

print("Namaste! Welcome to the World Of Smart Replies.")
print("Ask me anything basic and let's get chatting!")
print("Type 'exit' to end the conversation.")

#ChatBot Memory Creation [dictionary of responses]
responses = {
    "hello": "Hi! Welcome 😊 How can I help you?",
    "how are you": "I’m doing great! Thanks for asking 💗",
    "who are you": "I’m your personal AI chatbot 🤖✨",

    "what is your name": "I’m Gauri’s personal chatbot! 🌸",
    "who is gauri": "Gauri is a BCA student who loves learning, creating and exploring new things! 💻✨",

    "what do you study": "I study BCA and I’m interested in technology and programming. 💻",
    "what is your favourite subject": "Python is definitely one of my favourites! 🐍",
    "do you like python": "Yes! Python is simple, powerful and fun to learn. 🐍",

    "what is your hobby": "I love coding, designing and exploring new things! 💻🎨",
    "what is your goal": "My goal is to become better at technology and build amazing projects! 🚀",
    "what is your favourite food": "I love pizza and pasta! 🍕🍝",

    "motivate me": "Keep going! Every small step takes you closer to your goal. 🌟",
    "i am sad": "I’m sorry you’re feeling this way. Take a breath, you’ve got this. ❤️",
    "i am happy": "Yay! That’s wonderful to hear! Keep that smile going. 😊",
    
    "what can you do": "I can answer basic questions, motivate you and have a simple conversation with you! 🤖",
    "thank you": "You’re most welcome! 💕",
    "bye": "Goodbye! Have a wonderful day! 👋"
}

while True:
    user_input = input("Please ask your question: ")
    if user_input.lower() == "exit":
        time.sleep(1)
        print("Chatbot: Goodbye! Have a great day! 👋")
        break
    time.sleep(1)
    reply = get_response(user_input)
    print("Chatbot:", reply)

# Method/Function to get response from the chatbot
def get_response(user_input):
    user_input = user_input.lower()
    for each_key in responses:
        if each_key in user_input:
            return responses[each_key]
    return responses.get(user_input, "I'm not sure how to respond to that. Can you try asking something else?")

# Take user input and provide response

while True:
    user_input = input("please ask your question: ")
    reply= get_response(user_input)
    print("Chatbot: ", reply)

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! Have a great day! 👋")
        break

def get_response(user_input):
    user_input = user_input.lower()

    if "sad" in user_input:
        return "I'm sorry you're feeling sad. Don't worry, better days are coming! ❤️"

    elif "happy" in user_input:
        return "Yay! I'm so happy that you're happy! Keep smiling! 😊✨"

    for each_key in responses:
        if each_key in user_input:
            return responses[each_key]

    return "I'm not sure how to respond to that. Can you try asking something else?"
