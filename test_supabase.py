
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

try:
    if not url or not key:
        raise ValueError("Supabase credentials are missing.")

    supabase = create_client(url, key)

    incidents = supabase.table("incidents").select("*").limit(1).execute()

    feedback = supabase.table("feedback").select("*").limit(1).execute()

    print("Supabase connection successful!")
    print("Incidents table accessible!")
    print("Feedback table accessible!")

except Exception as e:
    print("Connection failed:", e)
