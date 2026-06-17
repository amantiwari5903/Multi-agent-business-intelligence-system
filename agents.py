from crewai import Agent, LLM

llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

data_analyst = Agent(
    role="Data Analyst",
    goal="Analyze business data and find insights",
    backstory="Expert in data analytics and statistics",
    llm=llm,
    verbose=True
)

business_analyst = Agent(
    role="Business Analyst",
    goal="Generate business recommendations",
    backstory="Expert in business intelligence",
    llm=llm,
    verbose=True
)

report_writer = Agent(
    role="Report Writer",
    goal="Create final report",
    backstory="Expert in professional reporting",
    llm=llm,
    verbose=True
)