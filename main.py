import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import StockAgents
from tasks import StockTasks

# 1. Load the secret key
load_dotenv()

if not os.environ.get("OPENAI_API_KEY"):
    print("ERROR: OpenAI API Key not found! Check your .env file.")
    exit()

# 2. Which company to analyze?
ticker = "NVDA"

print(f"### Starting analysis for {ticker} ###")

# 3. Initialize Agents and Tasks
agents = StockAgents()
tasks = StockTasks()

# Instantiate agents
agent_data = agents.data_analyst()
agent_analyst = agents.tech_analyst()
agent_writer = agents.writer_agent()

# Instantiate tasks
task1 = tasks.fetch_data_task(agent_data, ticker)
task2 = tasks.analysis_task(agent_analyst)
task3 = tasks.report_task(agent_writer)

# Set context (dependencies)
task2.context = [task1]
task3.context = [task2]

# 4. Assemble the Crew
crew = Crew(
    agents=[agent_data, agent_analyst, agent_writer],
    tasks=[task1, task2, task3],
    process=Process.sequential,
    verbose=True
)

# 5. Kickoff!
result = crew.kickoff()

print("\n\n########################")
print("## DONE! FINAL RESULT ##")
print("########################\n")
print(result)