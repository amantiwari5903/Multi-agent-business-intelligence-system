from crewai import Task
from agents import data_analyst, business_analyst, report_writer

analysis_task = Task(
    description="""
    Analyze the following dataset:

    {dataset_summary}

    Find:

    1. Statistical summary
    2. Important trends
    3. Outliers
    4. Key insights

    """,
    agent=data_analyst,
    expected_output="Detailed dataset analysis"
)

recommendation_task = Task(
    description="""
    Based on the dataset analysis, provide:

    1. Business recommendations
    2. Growth opportunities
    3. Risk factors
    4. Actionable suggestions

    """,
    agent=business_analyst,
    expected_output="Business recommendations"
)

report_task = Task(
    description="""
    Create a professional business report including:

    - Dataset Summary
    - Analysis Findings
    - Business Recommendations
    - Final Conclusion

    """,
    agent=report_writer,
    expected_output="Professional business report"
)