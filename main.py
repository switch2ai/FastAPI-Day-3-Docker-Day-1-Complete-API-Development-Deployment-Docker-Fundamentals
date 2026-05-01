from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def greet():
    return "Hello"

model_db = [
    {"name" : "BERT", "task" : "Text-Classification", "likes" : 500},
    {"name" : "GPT", "task" : "Text-Generation", "likes" : 5000},
    {"name" : "GPT-2", "task" : "Text-Generation", "likes" : 7800},
    {"name" : "Deepseek", "task" : "Text-Generation", "likes" : 1500},
]


@app.get("/models")
def get_models():
    return model_db


class InputData(BaseModel):
    name : str
    task : str
    likes : int = 0

@app.post("/models")
def add_model(data:InputData):
    model_db.append(data)
    return "Model added successfully!!"

@app.delete("/models/{model_name}")
def delete_model(model_name):
    for ind, mod in enumerate(model_db):
        if mod["name"] == model_name:
            model_db.pop(ind)

            return f"{model_name} is deleted!!"
        

@app.put("/models/{model_name}")
def update_model(name : str, change: InputData):
    for ind, mod in enumerate(model_db):
        if mod["name"] == name:
            model_db[ind] = dict(change) 

            return model_db


