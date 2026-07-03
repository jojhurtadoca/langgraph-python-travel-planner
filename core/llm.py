from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# "Cheap" / Fast model
fast_llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# Qwen model (excellent for reasoning and code)
qwen_llm = ChatGroq(model="qwen/qwen3.6-27b", temperature=0)

# "Powerful" / Expert model
powerful_llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

# Default for simple tasks
llm = qwen_llm
