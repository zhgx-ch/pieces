from crewai import Agent, Task, Crew
from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()
researcher = Agent(
    role="研究员",
    goal="找出 2025 年 AI 最新趋势",
    backstory="你是资深技术调研专家",
    tools=[search],
    verbose=True)
writer = Agent(
    role="撰稿人",
    goal="用中文写一段 200 字摘要",
    backstory="你擅长把技术干货写成通俗短文",
    verbose=True)

t1 = Task(description="搜索并整理 5 条 2025 年 AI 趋势", agent=researcher)
t2 = Task(description="根据搜索结果写 200 字中文摘要", agent=writer)

crew = Crew(agents=[researcher, writer], tasks=[t1, t2], verbose=2)
result = crew.kickoff()
print(result)