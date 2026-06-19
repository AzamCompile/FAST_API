from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Model
class Item(BaseModel):
    name: str


items = []


# Home
@app.get("/")
def root():
    return {"message": "Hello World"}


# CREATE
@app.post("/items")
def create_item(item: Item):
    items.append(item.name)
    return {
        "message": "Item created",
        "items": items
    }


# READ ALL
@app.get("/items")
def get_items():
    return items


# READ ONE
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")

    return {
        "id": item_id,
        "name": items[item_id]
    }


# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")

    items[item_id] = item.name

    return {
        "message": "Item updated",
        "items": items
    }


# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")

    deleted_item = items.pop(item_id)

    return {
        "message": "Item deleted",
        "deleted": deleted_item,
        "items": items
    }