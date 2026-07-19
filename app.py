import pandas as pd
world_data = pd.read_csv("2026_QS_World University_Rankings.csv")
indian_data = pd.read_csv("Indian_Engineering_Colleges_Dataset.csv")
print("World dataset shape:", world_data.shape)
print("Indian dataset shape:", indian_data.shape)

print("\nWorld dataset columns:")
print(world_data.columns)

print("\nIndian dataset columns:")
print(indian_data.columns)
print("=" * 50)
print("WELCOME TO STUDENT CHATBOT")
print(world_data.head())
print(indian_data.head())

print("=" * 50)

name = input("Enter your name: ")
print(f"Hello {name}! I am your Student Chatbot.")

while True:
    user = input("You: ").lower()
    print("DEBUG:", repr(user))

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")
    elif user == "top universities":
        print(world_data.head(10))
    elif user == "top 10 colleges":
        print(indian_data.head(10))  
    elif user == "admission":
        print("Bot: Admission is open. Please visit the admission office or apply online.")  

    elif user == "courses":
        print("Bot: We offer BCA, BBA, B.Com, BA and B.Sc.") 
    elif user =="fees":
        print("Bot: Please contact the Accounts Office for fee details.")
    elif user == "timetable":
        print("Bot: College starts at 9:00 AM and ends at 4:00 PM.")

    elif user == "library":
        print("Bot: Library timings are 9:00 AM to 5:00 PM.")

    elif user == "contact":
        print("Bot: Email: info@college.com")
        print("Bot: Phone: +91-9876543210")

    elif user == "exam":
         print("Bot: Exams start next month.")
    elif user == "help":
        print("""
Available Questions:
- hello
- top universities
- top 10 colleges
- courses
- fees
- exam
- timetable
- library
- admission
- contact
- bye
""")

    elif user == "bye":
        print("Bot: Thank you for using the Student Chatbot.")
        print("Bot: Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand your question.")
        print("Type 'help' to see available commands.")
        