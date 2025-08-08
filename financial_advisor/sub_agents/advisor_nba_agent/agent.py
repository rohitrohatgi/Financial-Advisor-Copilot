from google.adk.agents import Agent
from .tools.bigquery_tool import get_customer_footprint_data, get_customer_profile_data, get_customer_deposit_data, get_customer_transaction_data
from .prompt import PROMPT_TEMPLATE

advisor_nba_agent = Agent(
    name="advisor_nba_agent",
    model="gemini-2.0-flash",
    description="An AI-powered Financial Advisor Copilot for prioritizing daily tasks and recommending Next Best Actions (NBA).",
    instruction=PROMPT_TEMPLATE,
    tools=[get_customer_footprint_data, get_customer_profile_data, get_customer_deposit_data, get_customer_transaction_data]
)