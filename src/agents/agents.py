from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from src.tools.tools import web_search, scrape_url
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen" , temperature=0)

def build_search_agent():
    return create_agent(model = llm , tools = [web_search])

def build_reader_agent():
    return create_agent(model = llm , tools = [scrape_url])

writer_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an expert research writer. Write clear, insightful, and well-structured report."),
        (
            "human",
            "Write a detailed report on the following topic: {topic}\n\n"
            "Research gathered: {research}\n\n"
            "Structure the report as:\n"
            "- Introduction\n"
            "- Key Findings\n"
            "- Conclusion\n"
            "- Sources\n"
            "Be detailed, factual and professional.",
        ),
    ]
)

writer_chain = writer_prompt | llm | StrOutputParser() 





critic_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an expert research critic. Critically analyze the report and provide constructive feedback.",
        ),
        (
            "human",
            "Critically analyze the following report: {report}\n\n"
            "Provide constructive feedback on:\n"
            "- Score: X/10\n"
            "- Strengths:\n"
            "  - ...\n"
            "  - ...\n"
            "- Areas for Improvement\n"
            "- One line verdict\n"
            "Be detailed, factual and professional.",
        ),
    ]
)

critic_chain = critic_prompt | llm | StrOutputParser()