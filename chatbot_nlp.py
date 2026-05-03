import nltk
from nltk.chat.util import Chat, reflections

# Download required NLTK data (first time only)
nltk.download('punkt', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# Knowledge base for GK / Computer / DSA
gk_pairs = {
    "what is computer": "A computer is an electronic device that processes data and performs tasks according to instructions.",
    "what is dsa": "DSA stands for Data Structures and Algorithms, which are ways to store and process data efficiently.",
    "what is algorithm": "An algorithm is a step-by-step procedure to solve a problem or perform a task.",
    "what is data structure": "A data structure is a way to store and organize data for efficient access and modification.",
    "types of data structures": "Data structures are mainly classified as Linear (Array, Linked List, Stack, Queue) and Non-Linear (Tree, Graph, Heap).",
    "what is stack": "A stack is a linear data structure which follows Last In First Out (LIFO) principle.",
    "what is queue": "A queue is a linear data structure which follows First In First Out (FIFO) principle.",
    "what is linked list": "A linked list is a linear data structure where elements are connected using pointers.",
    "who is alan turing": "Alan Turing was a mathematician and computer scientist who is considered the father of theoretical computer science and AI.",
    "what is os": "OS stands for Operating System, which manages computer hardware and software resources."
}

# Define pattern-response pairs for chat
pairs = [
    [
        r"(hi|hello|hey|hii|hola)",
        ["Hello there!", "Hi! How can I help you?", "Hey! Nice to see you 😊"]
    ],
    [
        r"what is your name ?",
        ["I am your friendly chatbot.", "You can call me Chatty 🤖."]
    ],
    [
        r"how are you ?",
        ["I'm doing great, thanks for asking!", "Feeling awesome today! What about you?"]
    ],
    [
        r"(.*) your name ?",
        ["I’m Chatbot created using NLTK.", "You can call me your assistant bot!"]
    ],
    [
        r"(.*) (created|made) you ?",
        ["I was created by a Python developer using the NLTK library 🐍."]
    ],
    [
        r"(.*) help (.*)",
        ["Sure! I can answer basic questions, GK, and chat with you 😊."]
    ],
    [
        r"(bye|goodbye|see you|quit|exit)",
        ["Goodbye 👋! Have a great day!", "Bye! See you soon!"]
    ],
    [
        r"(.*)",
        ["I'm not sure I understand. Could you rephrase that?", 
         "Hmm... interesting! Tell me more 🤔."]
    ],
]

# Create chatbot instance
chatbot = Chat(pairs, reflections)

print("🤖 NLTK Chatbot: Hello! Type 'bye' or 'quit' to exit.\n")
print("💡 You can ask basic Computer/DSA questions too (e.g., 'what is DSA', 'what is stack').\n")

# Manual input loop with GK check
while True:
    user_input = input("You: ").strip().lower()
    
    if user_input in ["bye", "quit", "exit"]:
        print("Bot: Goodbye! 👋 Have a great day!")
        break
    
    # Check if input matches GK questions
    if user_input in gk_pairs:
        print("Bot:", gk_pairs[user_input])
    else:
        response = chatbot.respond(user_input)
        if response:
            print("Bot:", response)
        else:
            print("Bot: Sorry, I didn't understand that 🤔")

print("Chat ended.")
