# If you dont use pipenv uncomment the following:
# from dotenv import load_dotenv
# load_dotenv()

# Step1: Setup API Keys for Groq, OpenAI and Tavily
import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

# Step2: Setup LLM & Tools
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

# Step3: Setup AI Agent with Search tool functionality
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

def get_ai_response(
    model_name: str,
    model_provider: str,
    system_prompt: str,
    messages: list,
    allow_search: bool
) -> str:
    """
    Generates an AI response given model settings and user messages.
    """

    # Pick the model
    if model_provider == "Groq":
        llm = ChatGroq(model=model_name)
    elif model_provider == "OpenAI":
        llm = ChatOpenAI(model=model_name)
    else:
        raise ValueError("Invalid model provider")

    # Optionally enable search tool
    tools = [TavilySearchResults(max_results=2)] if allow_search else []

    # Create agent with tools and system prompt
    agent = create_react_agent(
        model=llm,
        tools=tools,
        state_modifier=system_prompt
    )

    # Prepare state
    state = {"messages": messages}

    # Invoke the agent
    response = agent.invoke(state)

    # Extract AI messages
    ai_messages = [
        message.content
        for message in response.get("messages")
        if isinstance(message, AIMessage)
    ]

    # Return last message
    if ai_messages:
        return ai_messages[-1]
    else:
        return "No response generated."
