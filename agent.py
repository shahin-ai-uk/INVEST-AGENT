import os
import yfinance as yf
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchResults
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.tools import tool
import operator
import dotenv

dotenv.load_dotenv()


@tool
def get_stock_price(ticker: str):   
    """Get the current stock price and basic info for a given ticker (e.g., AAPL, TSLA)."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        price = info.get('currentPrice', 'N/A')
        mcap = info.get('marketCap', 'N/A')
        high = info.get('fiftyTwoWeekHigh', 'N/A')
        summary = info.get('longBusinessSummary', '')[:200]
        return f"Ticker: {ticker}\nPrice: ${price}\nMarket Cap: {mcap}\n52W High: {high}\nSummary: {summary}..."
    except Exception as e:
        return f"Error fetching stock data: {e}"

@tool
def get_financial_news(query: str):    
    """Search for the latest financial news about a company."""
    search = DuckDuckGoSearchResults()
    return search.run(query)

tools = [get_stock_price, get_financial_news]


class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]


def agent_node(state: AgentState):     
    llm = ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0
    ).bind_tools(tools)
    
    response = llm.invoke(state['messages'])
    return {"messages": [response]}

def tool_node(state: AgentState):    
    last_message = state['messages'][-1]
    tool_calls = last_message.tool_calls
    
    results = []
    for call in tool_calls:
        print(f"  Agent is calling tool: {call['name']}...")
        
        if call['name'] == "get_stock_price":
            result = get_stock_price.invoke(call['args'])
        elif call['name'] == "get_financial_news":
            result = get_financial_news.invoke(call['args'])
        else:
            result = "Unknown tool"       
        
        results.append(
            {"role": "tool", "content": str(result), "tool_call_id": call['id'], "name": call['name']}
        )
            
    return {"messages": results}

def should_continue(state: AgentState):    
    last_message = state['messages'][-1]    
    if last_message.tool_calls:
        return "tools"
    return END


workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)

workflow.set_entry_point("agent")
workflow.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
workflow.add_edge("tools", "agent")

app = workflow.compile()


def run_financial_analysis(company_name):
    print("\n" + "="*40)
    print(f"INVEST-AGENT: Made by Shahin Shah")
    print("="*40 + "\n")

    print(f"INVEST-AGENT Starting Analysis for: {company_name}...\n")
    
    initial_prompt = f"""
    You are a Senior Financial Analyst. 
    1. Get the current stock price for {company_name}.
    2. Search for the latest news about {company_name}.
    3. Write a short 'Investment Memo' summarizing the financial health and news sentiment.
    4. Conclude with a clear recommendation: BUY, SELL, or HOLD.
    """
    
    inputs = {"messages": [HumanMessage(content=initial_prompt)]}    
    
    for event in app.stream(inputs):        
        pass
            
    
    final_response = event['agent']['messages'][-1].content
    print("\n" + "="*40)
    print(f"FINAL MEMO: {company_name.upper()}")
    print("="*40 + "\n")
    print(final_response)

#Tesla / Nvidia / Meta / Amazon / Google
run_financial_analysis("Meta")