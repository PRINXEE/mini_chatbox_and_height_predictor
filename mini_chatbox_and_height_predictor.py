from sklearn.tree import DecisionTreeClassifier
import time as t
import datetime

def mini_chatbot():
    def chatbot(user_input):
        user_input = user_input.lower()
        if "hi" in user_input or "hello" in user_input or "hey" in user_input or "hy" in user_input:
            return "Hello! How are you today"
        elif "how are you" in user_input:
            return "I dey fine thank you asking"
        elif "your name" in user_input:
            return "My name na the Pigin Bot"
        elif "date" in user_input:
            today = datetime.date.today()
            return f"Today na {today}"
        elif "time" in user_input:
            time = t.localtime()
            return f'The time na {time}'
        elif "joke" in user_input:
            print("ChatBot: You relly want make i tell you joke")
            user_input = input("You: ")
            if "yes" in user_input:
                return "story! story!! story!!! once upon a time that the end of the joke"
            else:
                return "you no want the joke thank god"
        elif "who create you" in user_input:
            return "i was build by my oga and him name na Muhammad"
        elif "bye" in user_input:
            return "Bye! bye! oooooo we go talk letter be that na"
        else:
            return "Chai!!! i never sabi that one first i still they learn from my Oga"
    print("ChatBot: Hello! Type 'bye' to stop disturbing me")
    while True:
        user_input = input("You: ")
        response = chatbot(user_input)
        print("ChatBot:", response)

        if "bye" in user_input.lower():
            break

def mini_height_predictor():
    # step 1: features of the rice (time, softness)
    x = [
        [120],  # dwarf
        [130],  # Escape dwarf
        [140],  # short
        [150],  # short
        [160],  # short
        [165],  # tall
        [170],  # tall
        [180],  # Very tall
        [190],  # Very tall
        [200]  # Extremely tall
    ]

    # step 2: Labels (Answers)
    y = ['Dwarf', 'Escape dwarf', 'Short', 'Short', 'Short', 'Tall', 'Tall', 'Very tall', 'Very tall', 'Extremely tall']

    # step three 3: Train the AI
    model = DecisionTreeClassifier()
    model.fit(x, y)

    while True:
        user_input = int(input("Enter Your Height in cm (e.g 170) or press -1 to quite: "))

        if user_input == -1:
            print("Thank you for using this mini application")
            break
        else:
            # step 4: test the AI
            print(f"{user_input} cm height is ->", model.predict([[user_input]]))  # try predict
            # print("165 cm height is what ->", model.predict([[165]]))   # try predict
            # print("18 mins, soft rice ->", model.predict([[50, 0]]))   # try predict
while True:
    print("Welcome to Mini AI choose from the following \n 1. ChatBox \n 2. Height Predictor \n 3. To Quit: ")
    choice = int(input("Enter any of the following number to perform any of the actions: "))
    if choice == 1:
        mini_chatbot()
    elif choice == 2:
        mini_height_predictor()
    elif choice == 3:
        break
    else:
        print("Invalid Choice")