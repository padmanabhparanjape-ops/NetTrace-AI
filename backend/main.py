
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define the structure of a transaction
class Transaction(BaseModel):
    sender: str
    receiver: str
    amount: float

# Temporary storage
transactions = []


@app.get("/")
def home():
    return {"message": "Hello"}


@app.get("/transactions")
def get_transactions():
    return {"transactions": transactions}


@app.post("/transactions")
def add_transaction(transaction: Transaction):
    transactions.append(transaction.model_dump())

    return {
        "message": "Transaction added successfully",
        "transaction": transaction
    }
