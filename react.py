from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch 

load_dotenv()

@tool
def triple(num:float) -> float:
    """
    num : a number to triple
    returns triple of num
    """

    return 3*float(num)

tools = [TavilySearch(max_results = 1) , triple]

llm = ChatOllama(model = "gemma4:12b-it-q4_K_M", temperature = 0).bind_tools(tools)







