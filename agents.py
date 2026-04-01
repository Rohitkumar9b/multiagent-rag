from langchain.chat_models import ChatOpenAI
from langchain.agents import initialize_agent
from langchain.agents import AgentType

from tools import sql_query_tool, vector_search_tool
from config import MODEL

llm = ChatOpenAI(model=MODEL)

def databricks_agent():
    return initialize_agent(
        tools=[sql_query_tool],
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

def vector_agent():
    return initialize_agent(
        tools=[vector_search_tool],
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )