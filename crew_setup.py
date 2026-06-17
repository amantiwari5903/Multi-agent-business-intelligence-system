from crewai import Crew
from agents import data_analyst, business_analyst, report_writer
from tasks import analysis_task, recommendation_task, report_task

crew = Crew(
    agents=[
        data_analyst,
        business_analyst,
        report_writer
    ],
    tasks=[
        analysis_task,
        recommendation_task,
        report_task
    ],
    verbose=True
)