from langchain.tools import tool

@tool
def sql_query_tool(query: str):
    # Mock Databricks query
    return f"Executed SQL query: {query}"

@tool
def vector_search_tool(query: str):
    # Mock RAG
    return f"Top documents related to: {query}"