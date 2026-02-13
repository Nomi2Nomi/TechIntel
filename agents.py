from crewai import Agent
from langchain_openai import ChatOpenAI
from tools import StockPriceTool, CompanyNewsTool, ChartGenerationTool
import os

# Настройка LLM
my_llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=os.environ.get("OPENAI_API_KEY")
)


class StockAgents:

    def data_analyst(self):
        return Agent(
            role='Data Ingestion Specialist',
            goal='Retrieve accurate stock prices and latest news for {ticker}',
            backstory='You are a data analyst. Your job is to fetch raw numbers and facts without analyzing them.',
            tools=[StockPriceTool(), CompanyNewsTool()],
            llm=my_llm,
            verbose=True,
            allow_delegation=False
        )

    def tech_analyst(self):
        return Agent(
            role='Investment Analyst',
            goal='Analyze the stock trend of {ticker} based on provided data',
            backstory='You are an experienced trader. You look at numbers and see market trends (Bullish/Bearish).',
            llm=my_llm,
            verbose=True,
            allow_delegation=False
        )

    def writer_agent(self):
        return Agent(
            role='Report Writer',
            goal='Write a professional investment report for {ticker} in English',
            backstory='You are a financial journalist. You write clear, concise, and data-driven articles.',
            llm=my_llm,
            verbose=True,
            allow_delegation=False,
            tools = [StockPriceTool(), CompanyNewsTool(), ChartGenerationTool()]
        )