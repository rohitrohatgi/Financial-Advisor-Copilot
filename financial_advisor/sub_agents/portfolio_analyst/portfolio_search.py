# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tool to query BigQuery client_portfolio table for tickers in a portfolio."""

from google.cloud import bigquery
from google.adk.tools import ToolContext

# TODO: Set your project, dataset, and table names here
PROJECT = "ctrl-ai-disrupt-1-d043"
DATASET_ID = "tables"
TABLE_ID = "client_portfolio"

try:
    client = bigquery.Client()
except Exception as e:
    print(f"Error initializing BigQuery client: {e}")
    client = None

def portfolio_search(string: str):
    """
    Query BigQuery to get the list of tickers for a given portfolio.
    Args:
        tool_context (ToolContext): Contains user input, expects portfolio name in user_content.parts[0].text
    Returns:
        str: Markdown list of tickers or error message.
    """
   # portfolio_name = tool_context.user_content.parts[0].text
    portfolio_name = string.strip()


    if client is None:
        return "BigQuery client initialization failed. Cannot execute query."

    query = f"""
        SELECT ticker
        FROM `{PROJECT}.{DATASET_ID}.{TABLE_ID}`
        where portfolio = '{portfolio_name}'
    """
    print("Running query --- ",query)
    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter("portfolio_name", "STRING", portfolio_name)
        ]
    )
    try:
        results = client.query(query, job_config=job_config).result()
        print("Portfolio name",portfolio_name)
        print("Total of results",results.total_rows)

    

        tickers = [row.ticker for row in results]
        if not tickers:
            return f"No tickers found for portfolio: {portfolio_name}"
        return "| Ticker |\n|---|\n" + "\n".join(f"| {t} |" for t in tickers)
    except Exception as e:
        return f"Error querying BigQuery: {e}"
