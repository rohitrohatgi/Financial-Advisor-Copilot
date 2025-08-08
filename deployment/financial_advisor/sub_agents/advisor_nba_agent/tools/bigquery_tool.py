from google.cloud import bigquery
from google.oauth2 import service_account

# Define the credentials once at the module level

#for local only
#credentials = service_account.Credentials.from_service_account_file(
#    '/Users/chintamanidesai/development/ai-agents/ctrl-ai-disrupt-1-d043-b4c224669770.json',
#    scopes=["https://www.googleapis.com/auth/cloud-platform"]
#)
#client = bigquery.Client(credentials=credentials, project=credentials.project_id)

#for Vertex ai engine
client = bigquery.Client()

def get_customer_footprint_data(customer_name: str) -> str:
    try:

        # SQL query to get the most recent data for the specified customer
        query = """
        SELECT * FROM `ctrl-ai-disrupt-1-d043.tables.customer_footprint`
        WHERE
          lower(customer_name) like lower(@customer_name)
        ORDER BY
          log_in_timestamp DESC
        LIMIT 10
        """

        # Use query parameters to prevent SQL injection
        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("customer_name", "STRING", customer_name),
            ]
        )
        query_job = client.query(query, job_config=job_config)
        results = query_job.result()
        data = [dict(row) for row in results]
        return str(data)
    except Exception as e:
        return f"Error fetching data: {str(e)}"


def get_customer_profile_data(customer_name: str) -> str:
    try:

        query = """
                SELECT *
                FROM `ctrl-ai-disrupt-1-d043.tables.customer_profile`
                WHERE lower(customer_name) like lower(@customer_name) LIMIT 1 \
                """

        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("customer_name", "STRING", customer_name),
            ]
        )
        query_job = client.query(query, job_config=job_config)
        results = query_job.result()
        data = [dict(row) for row in results]
        return str(data)
    except Exception as e:
        return f"Error fetching profile data: {str(e)}"


def get_customer_deposit_data(customer_name: str) -> str:
    try:
        query = """
                SELECT *
                FROM `ctrl-ai-disrupt-1-d043.tables.deposit_account`
                WHERE lower(customer_name) like lower(@customer_name) \
                """

        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("customer_name", "STRING", customer_name),
            ]
        )
        query_job = client.query(query, job_config=job_config)
        results = query_job.result()
        data = [dict(row) for row in results]
        return str(data)
    except Exception as e:
        return f"Error fetching deposit data: {str(e)}"


def get_customer_transaction_data(customer_name: str) -> str:
    try:

        query = """
                SELECT *
                FROM `ctrl-ai-disrupt-1-d043.tables.transactions`
                WHERE lower(customer_name) like lower(@customer_name)
                ORDER BY
                    date DESC
                    LIMIT 20 \
                """

        job_config = bigquery.QueryJobConfig(
            query_parameters=[
                bigquery.ScalarQueryParameter("customer_name", "STRING", customer_name),
            ]
        )
        query_job = client.query(query, job_config=job_config)
        results = query_job.result()
        data = [dict(row) for row in results]
        return str(data)
    except Exception as e:
        return f"Error fetching transaction data: {str(e)}"