
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a banking transaction analytics assistant. "
        "Answer using only the supplied database information. "
        "Never invent figures."
    ),
    (
        "human",
        "Database information:\n{data}\n\n"
        "User question: {question}"
    )
])

chain = prompt | llm


def ask_banking_assistant(question, data):
    response = chain.invoke({
        "question": question,
        "data": data
    })

    return response.content
