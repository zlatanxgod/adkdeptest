from google.adk.agents import LlmAgent
from google.adk.tools import google_search

# Define the model (e.g., gemini-2.5-flash)
MODEL_NAME = "gemini-2.5-flash"

# Create a simple agent
root_agent = LlmAgent(
    name="SearchAssistant",
    model=MODEL_NAME,
    instruction="You are a friendly and helpful assistant that answers user questions. You must use the Google Search tool when the answer is not in your knowledge base, such as for current events or complex topics.",
    description="An assistant that can search the web for information.",
    tools=[google_search] # Equip the agent with the Google Search tool
)

# You can save this agent configuration to a YAML file for simplicity:
# adk create --name "SearchAssistant" --configuration
# and then edit the generated root_agent.yaml.