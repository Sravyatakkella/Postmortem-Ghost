
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load API credentials
load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BASE_URL = os.getenv("HINDSIGHT_BASE_URL")

if not API_KEY or not BASE_URL:
    raise ValueError("Missing API credentials")

# Connect to Hindsight Cloud
client = Hindsight(
    base_url=BASE_URL,
    api_key=API_KEY
)

BANK_ID = "postmortem-ghost"

try:
    # Create a memory bank
    bank = client.create_bank(
        bank_id=BANK_ID,
        name="Postmortem Ghost"
    )

    print("Memory bank ready:", bank.bank_id)

    # Store a simulated production incident
    incident = """
    Incident: Payment Service Connection Timeout

    Service: Payment Service
    Root Cause: Database connection pool exhaustion.
    Symptoms: Payment requests timed out during high traffic.
    Failed Fix: Restarting the payment service did not solve the issue.
    Successful Fix: Correctly configuring the database connection pool limit.
    Outcome: Payment requests recovered.
    """

    client.retain(
        bank_id=BANK_ID,
        content=incident,
        context="Simulated production incident",
        metadata={
            "service": "payment-service",
            "type": "incident"
        }
    )

    print("Incident retained successfully!")

    # Retrieve the stored incident
    result = client.recall(
        bank_id=BANK_ID,
        query="What caused the payment service timeout and how was it resolved?"
    )

    print("\n--- RECALLED MEMORIES ---")

    if result.results:
        for memory in result.results:
            print(memory.text)
    else:
        print("No memories returned yet.")

except Exception as error:
    print("Hindsight error:", error)

finally:
    client.close()
