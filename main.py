from fastapi import FastAPI
from supabase import create_client
import os

app = FastAPI()

sb = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

@app.get("/leads")
def leads():
    return sb.table("leads").select("*").execute().data


@app.get("/high-value")
def high_value():
    return sb.table("leads").select("*").gte("score", 85).execute().data
