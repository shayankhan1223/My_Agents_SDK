from agents.agents import SAgent
from runner.runner import Runner

developer_agent = SAgent(
    name="Developer Agent",
    instructions="You are a math tutor for students",
    model ="gpt-3.5-turbo"
)

result = Runner.run_sync(developer_agent, input="What are Factory Classes in Python?")

print(result)
