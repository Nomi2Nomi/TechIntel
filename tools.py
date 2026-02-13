from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import yfinance as yf
import matplotlib.pyplot as plt
from duckduckgo_search import DDGS


# Описываем входные данные
class TickerInput(BaseModel):
    ticker: str = Field(description="The stock ticker symbol, e.g. NVDA or AAPL")


# Инструмент 1
class StockPriceTool(BaseTool):
    name: str = "Get Stock History"
    description: str = "Useful to get stock price history for the last month. Input: Ticker symbol."
    args_schema: Type[BaseModel] = TickerInput

    def _run(self, ticker: str) -> str:
        try:
            stock = yf.Ticker(ticker)
            history = stock.history(period="1mo")
            if history.empty:
                return "No stock data found."
            return history['Close'].to_string()
        except Exception as e:
            return f"Error fetching stock data: {str(e)}"


# Инструмент 2
class CompanyNewsTool(BaseTool):
    name: str = "Get Company News"
    description: str = "Searches the internet for the latest news about a company. Input: Ticker symbol."
    args_schema: Type[BaseModel] = TickerInput

    def _run(self, ticker: str) -> str:
        try:
            # Используем DuckDuckGo для поиска свежих новостей
            results = DDGS().text(keywords=f"{ticker} stock news", max_results=5)

            if not results:
                return "No news found."

            news_list = []
            for r in results:
                title = r.get('title', 'No Title')
                link = r.get('href', 'No Link')
                snippet = r.get('body', '')  # Краткое содержание
                news_list.append(f"Title: {title}\nSummary: {snippet}\nLink: {link}\n---")

            return "\n".join(news_list)

        except Exception as e:
            return f"Error searching for news: {str(e)}"


# Инструмент 3 (Для визуализации)
class ChartGenerationTool(BaseTool):
    name: str = "Generate Price Chart"
    description: str = "Generates a line chart of stock prices and saves it as 'chart.png'. Input: Ticker symbol."
    args_schema: Type[BaseModel] = TickerInput

    def _run(self, ticker: str) -> str:
        try:
            stock = yf.Ticker(ticker)
            history = stock.history(period="1mo")

            if history.empty:
                return "No data to plot."

            plt.figure(figsize=(10, 5))
            plt.plot(history.index, history['Close'], label='Close Price', color='blue')
            plt.title(f'{ticker} Stock Price (Last Month)')
            plt.xlabel('Date')
            plt.ylabel('Price (USD)')
            plt.legend()
            plt.grid(True)
            plt.savefig("chart.png")
            plt.close()

            return "Chart saved successfully as 'chart.png'. Mention this in the report."
        except Exception as e:
            return f"Error generating chart: {str(e)}"