import os

from dotenv import load_dotenv
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import PydanticOutputParser

from models import ResearchResponse
from tool import search_tool
from utils import parse_to_research_response

load_dotenv()




def main():
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")  # or gemini-2.5-pro, etc.

    parser = PydanticOutputParser(pydantic_object=ResearchResponse)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system",
             " You are a research assistant that gathers information on various topics only using necessary tools, wrap the output in this format and provide no other text\n{format_instructions}",
             ),
            (
                "placeholder", "{chat_history}"
            ),
            (
                "human", "{query}"
            ),
            ("placeholder", "{agent_scratchpad}"),
        ]

    ).partial(format_instructions=parser.get_format_instructions())

    tools = [search_tool]
    agent = create_tool_calling_agent(
        llm=llm,
        prompt=prompt,
        tools=tools
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True
    )
    query = input("Enter your research query: ")
    raw_response = agent_executor.invoke({"query": query})
    print(raw_response)
    model_text = raw_response.get("output", [{}])[0].get("text", "")
    structured_response = parse_to_research_response(parser=parser,text=model_text)
    print(structured_response)


if __name__ == "__main__":
    # Ensure your GOOGLE_API_KEY environment variable is set
    if "GOOGLE_API_KEY" not in os.environ:
        print("Please set the GOOGLE_API_KEY environment variable.")
    else:
        main()
