from langchain_community.chat_models import ChatOllama
from langchain.agents import AgentExecutor, create_tool_calling_agent

from tools.sql_tool import sql_tool
from agent.prompts import SYSTEM_PROMPT


def create_agent():
    llm = ChatOllama(
        model="mistral", 
        temperature=0
    )

    tools = [sql_tool]

    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT
    )

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )
