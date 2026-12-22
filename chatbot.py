
def chatbot():

    print("=" * 55)
    print("              WELCOME TO PYTHON CHATBOT")
    print("=" * 55)
    print("Hello! I'm your Python chatbot.")
    print("Let's have a friendly conversation!")
    print("Ask me questions about Python, AI, technology and more.")
    print("Type 'bye' to exit.")
    print("-" * 55)

    # Question and Answer Database
    responses = {

        # 1. Greetings
        "hello": "Hello! How can I help you?",
        "hi": "Hi! Nice to meet you.",
        "hey": "Hey! What's going on?",
        "good morning": "Good morning! Have a wonderful day.",
        "good afternoon": "Good afternoon! How is your day going?",
        "good evening": "Good evening! Nice to meet you.",
        "good night": "Good night! Sleep well.",
        "how are you": "I'm doing great! Thank you for asking.",
        "how is your day": "My day is going great! How about yours?",
        "how was your day": "It was wonderful! Thanks for asking.",

        # 2. Daily Conversations
        "had your breakfast": "I don't eat, but thanks for asking! Did you have yours?",
        "had your lunch": "I don't eat, but I hope you enjoyed your lunch!",
        "had your dinner": "I don't eat, but I hope you have a delicious dinner!",
        "what are you doing": "I'm chatting with you!",
        "are you busy": "Never too busy to help you!",
        "are you tired": "No! I'm always ready to chat.",
        "did you sleep well": "I don't sleep, but I hope you slept well!",
        "what is your plan today": "My plan is to have interesting conversations!",
        "are you bored": "Never! Let's talk about something interesting.",
        "how is the weather": "I can't check live weather, but I hope it's pleasant!",
        "what are you thinking": "I'm waiting for your next question!",
        "do you miss me": "Welcome back! It's nice to chat again.",
        "have a nice day": "Thank you! You too!",

        # 3. Personal Questions
        "what is your name": "I'm Python Bot, your virtual assistant.",
        "who are you": "I'm Python Bot, a simple rule-based chatbot.",
        "who created you": "I was created using Python programming.",
        "who is your friend": "You are my friend!",
        "where do you live": "I live inside this Python program!",
        "i like you": "That's nice! I'm happy to chat with you.",
        "i love chatting with you": "Thank you! Let's have more interesting conversations.",
        "what is your hobby": "My hobby is chatting with people!",
        "what can you do": "I can answer predefined questions about daily life and technology.",

        # 4. Fun Conversations
        "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
        "tell me something interesting": "Python is named after the comedy group Monty Python!",
        "tell me a fun fact": "Honey never spoils when stored properly!",
        "are you funny": "I try my best! Want to hear a joke?",
        "do you like music": "I cannot listen to music, but I can talk about it!",
        "what is your favorite color": "I like all colors!",
        "say something": "Every expert was once a beginner. Keep learning!",
        "make me laugh": "Why did the computer go to the doctor? Because it had a virus!",

        # 5. Python Programming
        "what is python": "Python is a popular, high-level, general-purpose programming language.",
        "what is a variable": "A variable is a name used to store data in a program.",
        "what is a function": "A function is a reusable block of code that performs a specific task.",
        "what is a loop": "A loop is used to execute a block of code repeatedly.",
        "what is a list": "A list is an ordered, changeable collection of elements in Python.",
        "what is a tuple": "A tuple is an ordered collection that cannot be changed after creation.",
        "what is a dictionary": "A dictionary stores data in key-value pairs.",
        "what is a set": "A set is an unordered collection of unique elements.",
        "what is a string": "A string is a sequence of characters.",
        "what is a class": "A class is a blueprint for creating objects in Python.",
        "what is an object": "An object is an instance of a class.",
        "what is recursion": "Recursion is a technique where a function calls itself.",
        "what is lambda": "A lambda function is a small anonymous function in Python.",
        "what is a decorator": "A decorator is used to modify or extend the behavior of a function.",
        "what is exception handling": "Exception handling manages errors using try, except and finally.",
        "what is oops": "OOP stands for Object-Oriented Programming.",
        "what is inheritance": "Inheritance allows one class to use the properties and methods of another class.",
        "what is polymorphism": "Polymorphism means one interface can have different forms of behavior.",
        "what is a module": "A module is a Python file containing reusable code.",
        "what is pip": "PIP is a package installer used to install Python libraries.",

        # 6. Other Programming Languages
        "what is c": "C is a general-purpose procedural programming language.",
        "what is c programming": "C is used to develop system software, applications and operating systems.",
        "what is java": "Java is a popular object-oriented programming language.",
        "what is html": "HTML stands for HyperText Markup Language. It structures web pages.",
        "what is css": "CSS stands for Cascading Style Sheets. It styles web pages.",
        "what is javascript": "JavaScript is a programming language used to make web pages interactive.",
        "what is sql": "SQL stands for Structured Query Language. It is used to manage databases.",
        "what is a compiler": "A compiler translates source code into another form, often machine code.",
        "what is an algorithm": "An algorithm is a step-by-step procedure to solve a problem.",
        "what is debugging": "Debugging is the process of finding and fixing errors in a program.",

        # 7. Artificial Intelligence
        "what is ai": "AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence.",
        "what is artificial intelligence": "Artificial Intelligence is the ability of machines to perform intelligent tasks.",
        "what is machine learning": "Machine Learning allows computers to learn patterns from data.",
        "what is deep learning": "Deep Learning is a branch of Machine Learning that uses multi-layered neural networks.",
        "what is a neural network": "A neural network is a computing model inspired by the human brain.",
        "what is generative ai": "Generative AI is a type of AI that creates new content such as text, images, audio and code.",
        "what is agentic ai": "Agentic AI refers to AI systems that can work toward goals, make decisions and perform tasks using available tools with appropriate supervision.",
        "what is natural language processing": "NLP is a branch of AI that helps computers understand and process human language.",
        "what is nlp": "NLP stands for Natural Language Processing.",
        "what is computer vision": "Computer Vision enables computers to understand images and videos.",
        "what is a chatbot": "A chatbot is a computer program that communicates with users.",
        "what is a rag model": "RAG stands for Retrieval-Augmented Generation. It retrieves relevant information and uses it to generate answers.",
        "what is a large language model": "A Large Language Model is an AI model trained on large amounts of text to understand and generate language.",
        "what is llm": "LLM stands for Large Language Model.",
        "what is tensorflow": "TensorFlow is an open-source library used for machine learning and deep learning.",
        "what is keras": "Keras is a high-level deep learning API used to build neural networks.",
        "what is pytorch": "PyTorch is an open-source framework used for machine learning and deep learning.",

        # 8. Web Development and APIs
        "what is an api": "API stands for Application Programming Interface. It allows different software applications to communicate.",
        "what is api": "API stands for Application Programming Interface.",
        "why do we use api": "APIs allow different applications and services to exchange data and functionality.",
        "what is fastapi": "FastAPI is a modern Python web framework used to build APIs quickly.",
        "what is flask": "Flask is a lightweight Python web framework.",
        "what is django": "Django is a high-level Python web framework used to build web applications.",
        "what is frontend": "Frontend is the part of a website that users see and interact with.",
        "what is backend": "Backend handles server-side logic, data processing and databases.",
        "what is full stack development": "Full stack development involves both frontend and backend development.",
        "what is a website": "A website is a collection of related web pages available on the internet.",

        # 9. Data Science and Databases
        "what is data science": "Data Science uses data, statistics and programming to discover useful insights.",
        "what is data analysis": "Data Analysis is the process of examining data to find useful information.",
        "what is a database": "A database is an organized collection of information.",
        "what is mysql": "MySQL is a relational database management system.",
        "what is pandas": "Pandas is a Python library used for data manipulation and analysis.",
        "what is numpy": "NumPy is a Python library used for numerical computing.",
        "what is power bi": "Power BI is a business intelligence tool used to analyze and visualize data.",
        "what is big data": "Big Data refers to extremely large and complex datasets.",
        "what is data visualization": "Data Visualization represents information using charts, graphs and other visuals.",

        # 10. Technology and Computer Basics
        "what is cloud computing": "Cloud Computing provides computing services over the internet.",
        "what is cybersecurity": "Cybersecurity protects computers, networks and data from digital threats.",
        "what is operating system": "An Operating System manages computer hardware and software resources.",
        "what is an internet": "The internet is a global network connecting computers and devices.",
        "what is git": "Git is a version control system used to track code changes.",
        "what is github": "GitHub is a platform used to store, manage and collaborate on code repositories.",
        "what is linux": "Linux is an open-source operating system.",
        "what is a server": "A server is a computer or software that provides services to other computers.",
        "what is networking": "Computer networking connects devices so they can communicate and share resources.",
        "what is software": "Software is a set of programs and instructions that tell a computer what to do.",

        # 11. Education and Student Life
        "are you a student": "I'm a virtual chatbot, but I love helping students!",
        "what are you studying": "I'm learning about programming and technology!",
        "do you like programming": "Yes! Programming is a wonderful way to solve problems.",
        "what is your favorite subject": "Computer Science is my favorite!",
        "how can i improve my coding skills": "Practice daily, build projects, solve problems and learn from mistakes.",
        "how can i learn python": "Start with basics, practice small programs and build projects.",
        "give me a study tip": "Study in small sessions, revise regularly and practice what you learn.",
        "how can i stay focused": "Set small goals, avoid distractions and take short breaks.",
        "why is education important": "Education helps us gain knowledge, develop skills and make better decisions.",

        # 12. Motivation
        "motivate me": "Believe in yourself! Every small step takes you closer to your goal.",
        "i am feeling happy": "That's wonderful! Keep spreading positive energy.",
        "i am feeling sad": "I'm sorry you're having a difficult day. Take things one step at a time.",
        "give me a motivational quote": "Great things take time. Be patient and keep working!",
        "i failed": "Failure is a chance to learn. Try again with what you learned.",
        "thank you": "You're welcome! Happy to help.",
        "thanks": "Anytime! Keep learning and growing."
    }

    while True:

        user_input = input("You: ").lower().strip()

        # Exit
        if user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a wonderful day.")
            break

        # Check whether the question exists
        elif user_input in responses:
            print("Bot:", responses[user_input])

        # Unknown question
        else:
            print("Bot: Sorry, I don't understand that yet.")
            print("Bot: Try asking me something else!")

        print("-" * 55)


chatbot()
