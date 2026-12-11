from langchain.tools import tool
import os
from dotenv import load_dotenv
import requests
from tavily import TavilyClient

from rich import print

from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def web_search(query : str) -> str:
    """ Search the web for relevant information based on the given query. Returns Title, URL, and Snippet of the top result. """
    result = tavily.search(query=query, num_results=1)

    out = []

    for r in result['results']:
        out.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content']}\n")
    return "\n---\n".join(out)