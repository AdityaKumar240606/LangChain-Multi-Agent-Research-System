from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from src.tools.tools import web_search, scrape_url
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model = "gpt-4o-mini" , temperature=0)

def search_agent():
    return create_agent(model = llm , tools = [web_search])

def build_reader_agent():
    return create_agent(model = llm , tools = [scrape_url])

writer_prompt = ChatPromptTemplate.from_messages([ "system" , "You are an expert research writer. Write clear, insightful, and well-structured report."],
                                                 ["human" , "Write a detailed report on the following topic: {topic}  "
                                                 "Research gathered : {research}"
                                                 "Structure the report as : "
                                                 "- Introduction"
                                                 "- Key Findings"
                                                 "- Conclusion"
                                                 "-Sources"
                                                 "Be detailed, factual and professional."],)

writer_chain = writer_prompt | llm | StrOutputParser() 





critic_prompt = ChatPromptTemplate.from_messages([ "system" , "You are an expert research critic. Critically analyze the report and provide constructive feedback."],
                                                 ["human" , "Critically analyze the following report: {report}"
                                                 "Provide constructive feedback on : "
                                                 "- Score: X/10"
                                                 "- Strengths : "
                                                 "  - ..."
                                                 "  - ... "
                                                 "- Areas for Improvement : "
                                                 "- One line verdict : "
                                                 "Be detailed, factual and professional."],)

critic_chain = critic_prompt | llm | StrOutputParser()