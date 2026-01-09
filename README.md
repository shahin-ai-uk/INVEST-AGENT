# InvestAgent: Autonomous Financial Analyst

![Status](https://img.shields.io/badge/Status-Active-green)
![Framework](https://img.shields.io/badge/Framework-LangGraph-blue)
![Model](https://img.shields.io/badge/Model-Llama--3.3--70B-orange)
![Tools](https://img.shields.io/badge/Tools-YFinance%20%7C%20DuckDuckGo-yellow)

## Project Overview

**InvestAgent** is an autonomous AI agent designed to act as a **Senior Financial Analyst**. Built using **LangGraph** and powered by Groq's **Llama-3.3-70B**, this agent is capable of planning, tool usage, and multi-step reasoning.

Unlike simple chatbots, InvestAgent autonomously:
1.  **Fetches Real-Time Data:** Retrieves live stock prices and market capitalization using `yfinance`.
2.  **Conducts Research:** Searches the web for the latest financial news and market sentiment using `DuckDuckGo`.
3.  **Synthesizes Information:** Combines quantitative data (price, caps) with qualitative data (news) to generate a professional Investment Memo.
4.  **Advises:** Provides a reasoned **BUY, SELL, or HOLD** recommendation.

## Key Features
* **Agentic Workflow:** Uses a StateGraph (Nodes & Edges) to decide when to call tools and when to generate answers.
* **Tool Calling:** The agent autonomously selects between `get_stock_price` and `get_financial_news` based on the user's request.
* **High-Performance Inference:** Powered by Groq for ultra-fast LPU inference speeds.
* **Structured Output:** Generates clean, professional investment memos suitable for financial review.

## Tech Stack
* **Orchestration:** [LangGraph](https://github.com/langchain-ai/langgraph) (State management)
* **LLM Engine:** Groq API (Llama-3.3-70b-versatile)
* **Tools:**
    * `yfinance`: For quantitative stock market data.
    * `DuckDuckGoSearchResults`: For real-time news retrieval.
* **Language:** Python 3.10+

## Sample Output

Below is a real execution of the agent analyzing **Meta Platforms (META)**:

```text
========================================
INVEST-AGENT: Made by Shahin Shah
========================================

INVEST-AGENT Starting Analysis for: Meta...

  Agent is calling tool: get_stock_price...
  Agent is calling tool: get_financial_news...

========================================
FINAL MEMO: META
========================================

Investment Memo:

The current stock price of Meta is $646.06, with a market capitalization of $1.63 trillion. 
The company's 52-week high is $796.25.

The latest news about Meta is focused on its development of products that enable people to connect...
However, there is also news about the company's involvement in the Stack Exchange family...

Based on the financial health and news sentiment, I conclude that Meta is a strong company with a solid market position. 
However, the news sentiment is mixed, with some positive developments and some potential risks.

Recommendation: HOLD. The current stock price is relatively high, and the market capitalization is large. 
While the company has a strong market position, the mixed news sentiment and potential risks suggest 
that it may be wise to hold off on buying or selling for now.