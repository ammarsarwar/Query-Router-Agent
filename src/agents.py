from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)


def router(state):

    query = state["query"]

    prompt = f"""
Classify the user query into ONLY one category.

Categories:

math
knowledge
summary

Examples:

"What is React?" -> knowledge

"What is 25 * 15?" -> math

"Summarize this text..." -> summary

User Query:
{query}

Return ONLY the category.
"""

    response = llm.invoke(prompt)

    route = response.content.strip().lower()

    print(f"\nRoute Selected: {route}")

    return {
        "route": route
    }


def knowledge_agent(state):

    query = state["query"]

    response = llm.invoke(
        f"""
Answer the following question clearly.

Question:
{query}
"""
    )

    return {
        "answer": response.content
    }


def summary_agent(state):

    query = state["query"]

    response = llm.invoke(
        f"""
Summarize the following text.

Text:
{query}
"""
    )

    return {
        "answer": response.content
    }


def math_agent(state):

    query = state["query"]

    response = llm.invoke(
        f"""
Solve the following math problem.

Show steps.

Problem:
{query}
"""
    )

    return {
        "answer": response.content
    }