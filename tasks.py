from crewai import Task

class StockTasks:

    def fetch_data_task(self, agent, ticker):
        return Task(
            description=f'Collect stock close prices and the latest 5 news headlines for {ticker}.',
            expected_output='A text containing a list of prices by date and a list of news headlines.',
            agent=agent
        )

    def analysis_task(self, agent):
        return Task(
            description='Analyze the provided data. Is the trend going up or down? Is the news sentiment positive or negative?',
            expected_output='A brief analysis: TREND (Bullish/Bearish) and key RISKS.',
            agent=agent
        )

    def report_task(self, agent):
        return Task(
            description='Write a final investment report in ENGLISH. Use data from previous tasks. You MUST generate a price chart using the ChartGenerationTool and save it.',
            expected_output='1. An image file named chart.png. 2. Investment memorandum in Markdown.',
            agent=agent,
            output_file='report.md'
        )