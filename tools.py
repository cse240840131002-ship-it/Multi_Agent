from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# we create our first tool using the @tool decorator. 
# This tool will perform a web search using the Tavily API and return the top result.
@tool
def web_search(query: str) -> str:
    """
    Perform a web search using Tavily API and return the top result.
    """
    results=tavily.search(query=query,max_results=5)
    
    out=[]
    for r in results['results']:
        out.append(
            f"title:{r['title']} \n url:{r['url']} \n snippet:{r['content'][:300]}\r"
        )
    return "\n----\n".join(out)

#this is second tool that will scrape the content of a given URL and return the text.
#  It uses the requests library to fetch the page and BeautifulSoup to parse the HTML. 
# It also removes script and style elements from the page before returning the text.
@tool
def scrape_url(url:str)->str:
    """
    Scrape the content of a given URL and return the text.
    """
    try:
        response = requests.get(url, timeout=10,headers={"User-Agent": "Mozilla/5.0"})  # Set a timeout for the request
        response.raise_for_status()  # Raise an error for bad responses
        soup = BeautifulSoup(response.text, 'html.parser')
        for tag in soup(['script', 'style','nav','footer']):
            tag.decompose()  # Remove script and style elements
        return soup.get_text(separator=' ', strip=True)[:3000]  # Return the first 3000 characters of text
    except Exception as e:
        return f"Error scraping URL: {str(e)}" 
