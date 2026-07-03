from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain #this imports the agents and chains that we created in agents.py. These agents and chains are used to perform tasks.

def run_research_pipeline(topic: str) -> dict:
   
    state={
    }
    #search agent is created here. It uses the web_search tool to perform a web search and return the top result.
    print("\n"+"="*50)
    print("step 1 : searching agent working ...")
    print("="*50+ "\n")


    search_agent = build_search_agent()
    search_result=search_agent.invoke({
        "messages": [("user",f"find recent , reliable and detailed information about {topic} and provide the top 5 results with their urls and snippets.")]
    })

    #here we are storing the search result in the state dictionary. 
    # The search result is a list of messages, and we are storing the last message's content in the state dictionary.
   
    state["search_result"]=search_result['messages'][-1].content
    print("\n search result \n",state["search_result"])

    #step 2 : scraping agent is created here. It uses the scrape_url tool to scrape the content of a given URL and return the text.
    print("\n"+"="*50)
    print("step 2 : scraping agent working ...")
    print("="*50+ "\n")

    reader_agent = build_reader_agent()
    #here we are scraping the content of the top result's url.
    reader_result=reader_agent.invoke({
              "messages":[("user",
                           f"based on following search result about '{topic}',"
                           f"pick the most relevent URLband scrapnit for deeper content.\n\n"
                           f"Search Result:\n{state['search_result'][:800]}"
                  
              )]  

    })

    state['scraped_content']=reader_result['messages'][-1].content

    print("\n Scraped content: \n",state['scraped_content'])


    #step 3 writer chain
    print("\n"+"="*50)
    print("step 3 : Writer drafting the report  ...")
    print("="*50+ "\n")

    research_combined = (
        f"SEARCH RESULT :\n{state['search_result']}\n\n"
        f"DETAILED SCRAPED CONTENT :\n{state['scraped_content']}"
    )

    state["report"]= writer_chain.invoke({
        "topic": topic,
        "research": research_combined,
    })

    print("\n Final Report\n",state['report'])


    #critic report

    print("\n"+"="*50)
    print("step 4 : Critic is reviwing the report ...")
    print("="*50+ "\n")
    
    state["Feedback"]=critic_chain.invoke({
        "report":state['report']
    })
    
    print("\n Critic Report \n ",state['Feedback'])

    return state


if __name__ == "__main__":
    topic=input("\n Enter a search topic :")
    run_research_pipeline(topic)