from langchain.agents import create_agent # this is the main function that creates an agent. It takes a model and a list of tools as input and returns an agent that can use those tools to perform tasks.
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate # this is used to create a prompt template for the agent. It takes a list of messages as input and returns a prompt that can be used to generate responses from the model.
from tools import web_search, scrape_url #this imports the tools that we created in tools.py. These tools are used by the agents to perform tasks.
from dotenv import load_dotenv #this is used to load environment variables from a .env file. It takes no input and returns nothing. It is used to load the API keys for the Tavily and OpenAI APIs.
import os
load_dotenv()

# model are defined here. You can change the model to any other model you want to use. 
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)
# first agent is created here. It uses the web_search tool to perform a web search and return the top result.
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search] #using only web_search tool for this agent because it is designed to perform web searches.
    )

#2nd agent is created here. It uses the scrape_url tool to scrape the content of a given URL and return the text.
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url] #using only scrape_url tool for this agent because it is designed to scrape the content of a given URL.
    )


# writer chain is created here. 
# It uses the web_search and scrape_url tools to perform a web search and scrape the content of a given URL and return the text.

writer_prompt=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", """Perform a web search for query and then scrape the content of the top result. 
     Return the scraped text.
     Topic:
     {topic}

     Research Gathered: 
     {research}

     Structured the report in the following format:
     - Introduction
     - Key Findings
     - Conclusion
     - Sources (List of URLs)
     Be detailed and provide a comprehensive report based on the research gathered.
     And factual and professional in your writing style.
     """),
])


# this is the output parser that will parse the output of the model and return a structured data. 
# It takes a schema as input and returns a parser that can be used to extract structured data from the model's output.
writer_chain = writer_prompt | llm

# critic_chain is created here. It uses the web_search and scrape_url tools to perform a web search and scrape the content of a given URL and return the text.
critic_prompt=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", """Review the reserch report below abd evaluate its accuracy, completeness, and clarity.
     
     Report: 
     {report}

     Respond in this exact format:
     Score:X/10

     Strengths:
     - ...
     - ...
     Areas for Improvement:
     - ...
     - ...

     One line verdict: ...

     """),
])
# this is the output parser that will parse the output of the model and return a structured data
critic_chain = critic_prompt | llm