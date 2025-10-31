from typing import Union
from enum import Enum

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None
    
class Enummodel (str,Enum):
    option1 = "option1"
    option2 = "option2"
    option3 = "option3"
@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    
    return {"item_id": item_id, "q": q}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}

@app.post("/items")
def create_item(item: Item):
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"item_id": item_id, "status": "deleted"}


@app.get("/enum/{option}")
def get_enum_option(option: Enummodel):
    if option == Enummodel.option1:
        return {"option": option, "description": "You selected option 1"}
    if option == Enummodel.option2:
        return {"option": option, "description": "You selected option 2"}
    return {"option": option, "description": "You selected option 3"}