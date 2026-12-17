
import os
import pandas as pd
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing.")

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)

INCIDENT_COLUMNS = [
    "id", "title", "service", "severity",
    "description", "root_cause", "failed_fixes",
    "resolution", "created_at"
]

FEEDBACK_COLUMNS = [
    "id", "service", "recommendation",
    "rating", "outcome", "comments", "created_at"
]


# 1. Initialize database
def init_db():
    # Tables are already created in Supabase.
    pass


# 2. Save incident
def save_incident(title, service, severity,
                  description, root_cause,
                  failed_fixes, resolution):

    data = {
        "title": title,
        "service": service,
        "severity": severity,
        "description": description,
        "root_cause": root_cause,
        "failed_fixes": failed_fixes,
        "resolution": resolution
    }

    supabase.table("incidents").insert(data).execute()


# Helper: Retrieve records with pagination
def fetch_records(table_name):

    records = []
    page_size = 500
    start = 0

    while True:

        response = (
            supabase.table(table_name)
            .select("*")
            .order("id", desc=True)
            .range(start, start + page_size - 1)
            .execute()
        )

        batch = response.data or []
        records.extend(batch)

        if len(batch) < page_size:
            break

        start += page_size

    return records


# 3. Retrieve all incidents
def get_incidents():

    records = fetch_records("incidents")

    return pd.DataFrame(
        records,
        columns=INCIDENT_COLUMNS
    )


# 4. Save feedback
def save_feedback(service, recommendation,
                  rating, outcome, comments):

    data = {
        "service": service,
        "recommendation": recommendation,
        "rating": rating,
        "outcome": outcome,
        "comments": comments
    }

    supabase.table("feedback").insert(data).execute()


# 5. Retrieve all feedback
def get_feedback():

    records = fetch_records("feedback")

    return pd.DataFrame(
        records,
        columns=FEEDBACK_COLUMNS
    )


if __name__ == "__main__":

    init_db()

    incidents = get_incidents()
    feedback = get_feedback()

    print("Supabase database connected successfully!")
    print("Total incidents:", len(incidents))
    print("Total feedback:", len(feedback))
