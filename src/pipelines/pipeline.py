from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

def run_reseach_pipeline(topic : str) -> str:
    state = {}
    
    print("\n"+" ="*50)
    print("step 1 - search agent is working")
    print("="*50)
    search_agent = build_search_agent()
    search_results = search_agent.invoke({"messages" : [("user" , f"Search for information on the topic: {topic}")]})
    state['search_results'] = search_results['messages'][-1].content

    print(f"Search Results: {state['search_results']}")


    print("\n"+" ="*50)
    print("step 2 - reader agent is working")
    print("="*50)
    reader_agent = build_reader_agent()
    reader_results = reader_agent.invoke({"messages" : [("user" , f"based on the following search results about {topic} , pick the most relevant URL and scrape it for deeper content. \n\n Search Results: {state['search_results'][:800]}")]})
    state['scapped_content'] = reader_results['messages'][-1].content
    print(f"\nscrapped content : \n{state['scapped_content']}")

    print("\n"+" ="*50)
    print("step 3 - writer agent is drafting the report")
    print("="*50)

    research_combined = (f"Search result : {state['search_results']} \n Detailed Scrapped content : {state['scapped_content']}")
    state['draft_report'] = writer_chain.invoke({"topic" : topic , "research" : research_combined})
    print(f"\nDraft Report: \n{state['draft_report']}")

    print("\n"+" ="*50) 

    print("step 4 - critic report is working")
    print("="*50)

    state['feedback'] = critic_chain.invoke({"report" : state['draft_report']})
    print(f"\nFeedback: \n{state['feedback']}")

    return state


    
