
import streamlit as st
import pandas as pd
from sqlalchemy import text
from src.database import engine, get_banking_summary
from src.banking_assistant import ask_banking_assistant

st.set_page_config(
    page_title="Banking Transaction Analytics",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Banking Transaction Analytics")
st.caption("PostgreSQL | Python | Pandas | LangChain | Groq")

# Load summary
summary = get_banking_summary()

col1, col2, col3 = st.columns(3)

col1.metric("Total Transactions", summary["total_transactions"])
col2.metric("Successful", summary["successful_transactions"])
col3.metric("Failed", summary["failed_transactions"])

st.divider()

# Credit and debit
col4, col5 = st.columns(2)

col4.metric("Successful Credit", f"₹{summary['total_credit']:,.2f}")
col5.metric("Successful Debit", f"₹{summary['total_debit']:,.2f}")

st.divider()

# Payment mode analysis
st.subheader("Payment Mode Analysis")

query = """
SELECT
    payment_mode,
    COUNT(*) AS total_transactions,
    SUM(amount) AS total_amount
FROM banking.transactions
GROUP BY payment_mode
ORDER BY total_transactions DESC;
"""

with engine.connect() as connection:
    payment_data = pd.read_sql(text(query), connection)

st.bar_chart(
    payment_data.set_index("payment_mode")["total_transactions"]
)

st.dataframe(payment_data, use_container_width=True)

st.divider()

# AI assistant
st.subheader("🤖 AI Banking Assistant")

question = st.text_input(
    "Ask a question about banking transactions:"
)

if st.button("Ask AI"):
    if question.strip():
        with st.spinner("Generating answer..."):
            data = str(summary)
            answer = ask_banking_assistant(question, data)

        st.write(answer)
    else:
        st.warning("Please enter a question.")
