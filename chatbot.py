print("=" * 60)
print("      AI POWERED STUDENT ASSISTANCE CHATBOT")
print("=" * 60)

name = input("Enter your name: ")

print(f"\nWelcome, {name}!")
print("I am your AI Student Assistant.")
print("You can ask me about:")
print("- Attendance")
print("- Fees")
print("- Exam")
print("- Library")
print("- Faculty")
print("- Placement")
print("- HOD")
print("- Timetable")
print("\nType 'exit' to close the chatbot.\n")
while True:
    question = input("You: ").lower()

    if question == "exit":
        print("\nBot: Thank you for using the AI Student Assistance Chatbot.")
        print("Have a great day!")
        break

    elif "attendance" in question:
        print("Bot: Students must maintain at least 75% attendance.")

    elif "fees" in question or "fee" in question:
        print("Bot: Please contact the Accounts Office for fee payment details.")

    elif "exam" in question:
        print("Bot: The exam timetable will be announced by the department.")

    elif "library" in question:
        print("Bot: The library is open from 9:00 AM to 5:00 PM.")
    elif "faculty" in question:
        print("Bot: Faculty details are available in the department office.")

    elif "placement" in question:
        print("Bot: Placement training starts from the pre-final year.")

    elif "hod" in question:
        print("Bot: Please contact the department office for HOD information.")

    elif "timetable" in question:
        print("Bot: The latest timetable is available on the department notice board.")

    elif "hello" in question or "hi" in question:
        print(f"Bot: Hello {name}! How can I help you?")

    elif "thank you" in question or "thanks" in question:
        print("Bot: You're welcome! Happy to help you.")

    else:
        print("Bot: Sorry! I couldn't understand your question.")
        print("Bot: Please ask about Attendance, Fees, Exam, Library, Faculty, Placement, HOD or Timetable.")
