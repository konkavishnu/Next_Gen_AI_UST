from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor # built in tool to help us with code execution
root_agent = Agent(
    model='Other models',
    name='code_executor_agent',
    description='A helpful assistant for code execution',
    instruction={ "Answer uuser questions accurately."
                 "When a question involves calculations or data analysis etc."
                 "that gets answered better by running code, write python code"
                 "and then execute it while explaining the results"},
    code_executor=BuiltInCodeExecutor()
)
