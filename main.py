from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/create-item-body")
def create_item(tomasz: dict = Body(...)):
    return {
        "message": f"Item created, NAME: {tomasz['name']}, QTY: {tomasz['quantity']}"
    }

@app.post("/create-student")
def create_student(data: dict = Body(...)):
    return {
        "message": f"Student created, NAME: {data['name']}, AGE: {data['age']}"
    }