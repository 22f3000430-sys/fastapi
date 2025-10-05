import pandas as pd
from typing import List, Optional
from fastapi import FastAPI, Query, Request
from starlette.middleware.cors import CORSMiddleware

# Initialize FastAPI
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"]
)

@app.middleware("http")
async def add_pna_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Private-Network"] = "true"
    return response

# Load CSV data
try:
    students_df = pd.read_csv("q-fastapi.csv")
except FileNotFoundError:
    students_df = pd.DataFrame(columns=["studentId", "class"])

@app.get("/api")
def get_students(class_filter: Optional[List[str]] = Query(None, alias="class")):
    if not class_filter:
        filtered_df = students_df
    else:
        filtered_df = students_df[students_df["class"].isin(class_filter)]
    return {"students": filtered_df.to_dict("records")}
