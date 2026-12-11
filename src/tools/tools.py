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
@tool
def web_search(query : str) -> str:
    """ Search the web for relevant information based on the given query. Returns Title, URL, and Snippet of the top result. """
    result = tavily.search(query=query, num_results=1)

    out = []

    for r in result['results']:
        out.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content']}\n")
    return "\n---\n".join(out)

@tool
def scrape_url(url:str) -> str :
    """ Scrape and extract clean readable content from URL. Uses multiple extraction strategies for better results. Returns the extracted content as a string. """
    headers = {
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36") , 
        "Accept-Language": "en-US,en;q=0.9",
        "Referrer": "https://www.google.com/"
    }
    try : 
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        html = response.text

        #Strategy 1: Use Trafilatura to extract content
        extracted = trafilatura.extract(html, include_comments=False, include_tables=False)

        if extracted and len(extracted.strip()) > 200:
            cleaned = re.sub(r'\s+', ' ', extracted)
            return cleaned[:2000]

        #Strategy 2: Use Readability to extract content
        doc = Document(html)
        clean_html = doc.summary()
        soup = BeautifulSoup(clean_html, 'html.parser')

        for tag in soup.find_all(['script', 'style', 'nav', 'footer', 'header', 'aside', 'form']):
            tag.decompose()

        text = soup.get_text(separator=' ', strip=True)
        if text and len(text.strip()) > 200:
                    cleaned = re.sub(r'\s+', ' ', text)
                    return cleaned[:2000]

        #Strategy 3: Fallback to BeautifulSoup to extract content
        soup = BeautifulSoup(html, 'html.parser')
        for tag in soup.find_all(['script', 'style', 'nav', 'footer', 'header', 'aside', 'form']):
            tag.decompose()
        text = soup.get_text(separator=' ', strip=True)
        cleaned = re.sub(r'\s+', ' ', text)
        return cleaned[:2000]

    except requests.exceptions.Timeout:
        return "Error: Timeout occurred while trying to scrape the URL."
    except requests.exceptions.HTTPError as e:
        return f"Error: HTTP error occurred while trying to scrape the URL. Status code: {e.response.status_code}"
    except Exception as e:
        return f"Error: An unexpected error occurred while trying to scrape the URL. Details: {str(e)}"
        


        
    