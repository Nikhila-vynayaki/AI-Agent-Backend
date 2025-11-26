from fastapi import FastAPI

app = FastAPI()

items=[
    {"id": 1, "name": "Item One"},
    {"id": 2, "name": "Item Two"},
    {"id": 3, "name": "Item Three"}
    
]

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get('/paths')
def path():
    return {"message": "This is a path endpoint"}
    return {"message": "This is a path endpoint"}
@app.get('/create/{id}')
def create_item(id:int):
    item= [item for item in items if item["id"] == id]
    return {"message": f"Item with id {id} created", "item": item}

@app.delete('/delete/{id}')
def delete_item(id: int):
    item= [item for item in items if item['id']!=id]
    return {"message": f"Item with id {id} deleted", "remaining_items": item}





