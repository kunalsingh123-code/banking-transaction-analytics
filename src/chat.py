
from database import get_banking_summary
from banking_assistant import ask_banking_assistant

def chat():
    data = get_banking_summary()

    print("\nBanking Analytics Assistant")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        answer = ask_banking_assistant(question, str(data))

        print("\nAssistant:", answer)


if __name__ == "__main__":
    chat()
