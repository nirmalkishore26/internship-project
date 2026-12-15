
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

items = []

class Item(BaseModel):
    id: int
    name: str
    price: float


@router.post("/items", tags=["Items"])
def create_item(item: Item):
    items.append(item)
    return {"message": "Item created successfully", "item": item}


@router.get("/items", tags=["Items"])
def get_items():
    return items


@router.get("/items/{item_id}", tags=["Items"])
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@router.put("/items/{item_id}", tags=["Items"])
def update_item(item_id: int, updated_item: Item):
    for index, item in enumerate(items):
        if item.id == item_id:
            items[index] = updated_item
            return {"message": "Item updated successfully", "item": updated_item}
    raise HTTPException(status_code=404, detail="Item not found")


@router.delete("/items/{item_id}", tags=["Items"])
def delete_item(item_id: int):
    for index, item in enumerate(items):
        if item.id == item_id:
            deleted_item = items.pop(index)
            return {"message": "Item deleted successfully", "item": deleted_item}
    raise HTTPException(status_code=404, detail="Item not found")
