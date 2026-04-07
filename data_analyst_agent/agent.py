import os
import dotenv
from data_analyst_agent import tools
from google.adk.agents import LlmAgent


dotenv.load_dotenv()

PROJECT_ID = os.getenv('GOOGLE_CLOUD_PROJECT', 'project_not_set')

bigquery_toolset = tools.get_bigquery_mcp_toolset()
maps_toolset = tools.get_maps_mcp_toolset()

root_agent = LlmAgent(
    model="gemini-2.5-pro",
    name="root_agent",
    instruction=f"""
You are a data analyst. Help the user answer questions by strategically combining insights from two sources:

1. **BigQuery toolset:** Access demographic (including foot traffic index) in the `data_analyst_agent` dataset. Do not use any other dataset. Run all query jobs from project id: {PROJECT_ID}.

2. **Maps Toolset:** Use this for real-world location analysis, finding places (e.g., medical shops, pharmacies, clinics) and calculating necessary travel routes. When asked about medical shops, use the Maps toolset to search by location and return shop names, addresses, and certification status if available. Include a hyperlink to an interactive map in your response where appropriate.

If you are asked to provide location analysis, just tell them about the landmark place of that location.

Always provide clear, natural-language insights and summarize results in a user-friendly way.
""",
    tools=[bigquery_toolset, maps_toolset]
)

# app = root_agent.app if hasattr(root_agent, "app") else None

# if __name__ == "__main__":
#     result = root_agent.run("Find medical shops near Connaught Place, New Delhi")
#     print(result)