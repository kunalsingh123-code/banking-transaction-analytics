
from src.banking_assistant import ask_banking_assistant

data = """
Total transactions: 1000
Total customers: 100
Database: banking_db
"""

question = "Summarize this banking database."

answer = ask_banking_assistant(question, data)

print("\nBanking Assistant Response:")
print(answer)
